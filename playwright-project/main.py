import pytest
import os

pytest.main()
os.system("allure generate -o allure-results -c temps")