# Local acceptance harness. Extend only simulation execute_phase transport.
import sys


from isaacsim_lab.agent_host import main
from isaacsim_lab.worker_session import IsaacWorkerSession

request = IsaacWorkerSession.request

def request_with_replay_timeout(self, method, arguments=None, *, cancel=None, timeout_s=None):
    if method == "execute_phase" and timeout_s is None:
        timeout_s = 2700.0
    return request(self, method, arguments, cancel=cancel, timeout_s=timeout_s)

IsaacWorkerSession.request = request_with_replay_timeout
sys.exit(main())
