import os
from supabase import create_client, Client

class SupabaseSingleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SupabaseSingleton, cls).__new__(cls)
            url: str = os.environ.get("SUPABASE_URL")
            key: str = os.environ.get("SUPABASE_KEY")
            cls._instance.client: Client = create_client(url, key)
        return cls._instance

    def get_client(self) -> Client:
        return self.client

supabase_client = SupabaseSingleton().get_client()
