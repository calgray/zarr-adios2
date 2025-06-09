from zarr_adios2.storage import Store
from zarr.testing import StoreTests  # noqa


class TestStore(StoreTests):
    def create_store(self, **kwargs):
        store = Store(**kwargs)
        # start with an empty store
        store.clear()
        return store
