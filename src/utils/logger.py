import logging
import time
from typing import Callable, Any

# Ensure logs directory exists
os_log_format = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
logging.basicConfig(
    level=logging.INFO,
    format=os_log_format,
    handlers=[
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("InstacartAnalysis")

def log_phase(phase_name: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator to log the start, completion, execution time, and errors of a pipeline phase."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            logger.info(f"Starting phase: {phase_name}")
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                duration = time.time() - start_time
                logger.info(f"Completed phase: {phase_name} in {duration:.2f} seconds")
                return result
            except Exception as e:
                logger.error(f"Failed phase: {phase_name} with error: {str(e)}", exc_info=True)
                raise e
        return wrapper
    return decorator
