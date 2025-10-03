from FeetleBase import FeetleBase


class Feetle:
    def __init__(self, *, intents=None, **options):
        self.instance = FeetleBase(intents=intents, **options)

    def __call__(self, *args, **kwargs):
        return self.instance
