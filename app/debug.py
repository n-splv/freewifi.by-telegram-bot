import signal
import pickle
import os
from typing import Any, Dict

DUMP_PATH: str = "/tmp/cache_dump.pkl"

def register_cache_dumper(
    objects_to_dump: Dict[str, Any],
    signal_type: signal.Signals = signal.SIGUSR2
) -> None:
    """
    Register a signal handler that serializes the given objects to a pickle file
    when the signal is received.

    :param objects_to_dump: Mapping of names to objects to dump.
    :param signal_type: Signal to listen for (default: SIGUSR2).
    """
    def handler(signum: int, frame: Any) -> None:
        dumped: Dict[str, Any] = {}
        errors: Dict[str, str] = {}

        # Try pickling each object; on failure, store its repr()
        for name, obj in objects_to_dump.items():
            try:
                pickle.dumps(obj)
                dumped[name] = obj
            except Exception as exc:
                errors[name] = repr(exc)
                dumped[name] = repr(obj)

        # Now write out both the successfully‐pickled objects and any errors
        payload = {
            "objects": dumped,
            "errors": errors,
        }
        try:
            with open(DUMP_PATH, "wb") as f:
                pickle.dump(payload, f)
            print(f"[signal_dumper] Dumped to {DUMP_PATH}; keys={list(dumped.keys())}; errors={list(errors.keys())}")
        except Exception as e:
            print(f"[signal_dumper] Failed to write dump file: {e}")

    signal.signal(signal_type, handler)
