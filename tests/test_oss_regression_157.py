from unittest import TestCase

import jsons


class TestWithLoad(TestCase):
    def test_loads_uses_configured_key_transformer(self):
        configured = jsons.JsonSerializable.with_load(
            fork=True, key_transformer=jsons.KEY_TRANSFORMER_SNAKECASE
        )

        class Car(configured):
            def __init__(self, service_url: str = ''):
                self.service_url = service_url

        car = Car.loads('{"serviceUrl":"url"}')

        assert car.service_url == 'url'
