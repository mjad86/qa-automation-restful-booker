import os

# Base URL of the public practice site. Can be overridden with an env variable.
BASE_URL = os.getenv("BASE_URL", "https://automationintesting.online")

# Public demo credentials given in the assessment brief (not real secrets).
ADMIN_USER = "admin"
ADMIN_PASSWORD = "password"

# The site is public and can be slow, so waits are generous.
DEFAULT_TIMEOUT = 15