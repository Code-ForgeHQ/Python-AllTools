# Configuration

Configuration can be loaded explicitly from a TOML file and overridden by environment variables.

Example:

~~~toml
[python_alltools]
log_level = "INFO"
plugin_autoload = false
request_timeout = 8.0
max_response_bytes = 2097152
workspace = "./workspace"
~~~

Load it:

~~~python
from python_alltools.core.config import load_config

config = load_config("python-alltools.toml")
~~~

Environment overrides use the PYTHON_ALLTOOLS_ prefix. Supported keys are LOG_LEVEL,
PLUGIN_AUTOLOAD, REQUEST_TIMEOUT, MAX_RESPONSE_BYTES, and WORKSPACE.
