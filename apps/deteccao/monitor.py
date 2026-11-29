"""Liga o stream de video ao registro de ocorrencias, sem bloquear os quadros."""
import base64
import logging
import threading
import time

import cv2
from django.db import connection

from .services import CLASSES_EPI, EPIS_AUSENTES, detectar_pessoas, registrar_deteccao

logger = logging.getLogger(__name__)

INTERVALO_REGISTRO = 5  # segundos entre tentativas, por camera e situacao
TEMPO_FALHA = 5         # segundos sem leitura ate declarar a camera offline

_lock = threading.Lock()
_ultima_leitura = {}    # camera_id -> instante da ultima leitura com sucesso
_ultima_tentativa = {}  # (camera_id, tem_ausente) -> instante da tentativa


def _em_segundo_plano(funcao, *args):
    def tarefa():
        try:
            funcao(*args)
        except Exception:
            logger.exception('Erro ao registrar deteccao do stream')
        finally:
            connection.close()

    threading.Thread(target=tarefa, daemon=True).start()


def _registrar_online(camera_id):
    registrar_deteccao(camera_id, 'ignorar', None, status_camera='online')


def _registrar_falha(camera_id):
    registrar_deteccao(camera_id, 'equipment_fault', 'nao_conforme', status_camera='offline')


def _registrar_analise(camera_id, epis_ausentes, frame):
    pessoas = detectar_pessoas(frame)
    if pessoas == 0:
        return
    _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
    registrar_deteccao(
        camera_id,
        'epi_ausente' if epis_ausentes else 'conformidade',
        'nao_conforme' if epis_ausentes else 'conforme',
        pessoas_detectadas=pessoas,
        epis_ausentes=epis_ausentes,
        frame_b64=base64.b64encode(buffer).decode('utf-8'),
    )


class MonitorStream:
    """Um por conexao de stream; os controles de tempo sao compartilhados."""

    def __init__(self, camera_id):
        self.camera_id = camera_id
        self.conectado = False
        self.falha_desde = None

    def leitura_ok(self):
        self.falha_desde = None
        _ultima_leitura[self.camera_id] = time.monotonic()
        if not self.conectado:
            self.conectado = True
            _em_segundo_plano(_registrar_online, self.camera_id)

    def leitura_falhou(self):
        """Retorna True enquanto ainda vale tentar reabrir a camera."""
        agora = time.monotonic()
        if self.falha_desde is None:
            self.falha_desde = agora
        if agora - self.falha_desde < TEMPO_FALHA:
            time.sleep(0.5)
            return True
        ultima = _ultima_leitura.get(self.camera_id)
        # Se outra conexao ainda le a camera, a falha e so desta conexao.
        if ultima is None or agora - ultima >= TEMPO_FALHA:
            _em_segundo_plano(_registrar_falha, self.camera_id)
        return False

    def analisar(self, frame, resultados):
        epis_ausentes = [
            CLASSES_EPI[int(box.cls[0])]
            for r in resultados for box in r.boxes
            if float(box.conf[0]) >= 0.5 and CLASSES_EPI.get(int(box.cls[0])) in EPIS_AUSENTES
        ]
        chave = (self.camera_id, bool(epis_ausentes))
        with _lock:
            agora = time.monotonic()
            anterior = _ultima_tentativa.get(chave)
            if anterior is not None and agora - anterior < INTERVALO_REGISTRO:
                return
            _ultima_tentativa[chave] = agora
        _em_segundo_plano(_registrar_analise, self.camera_id, epis_ausentes, frame.copy())
