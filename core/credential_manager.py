from storage.svault_repository import SvaultRepository
from model.models import VaultHeader, VaultPayload, CredentialEntry
import time
import dataclasses

class credentialManager:
    def __init__(self, dek: bytes, header: VaultHeader, payload: VaultPayload, repository: SvaultRepository):
        self.dek = dek
        self.header = header
        self.payload = payload
        self.repository = repository

    def add_credential(self, link:str, password: str, plataform: str, login: str) -> CredentialEntry:
        credential = CredentialEntry(
            id=self.payload.next_id,
            plataform=plataform,
            login=login,
            password=password,
            created_at=int(time.time()),
            link=link,
            updated_at=None
        )

        self.payload.entries.append(credential)
        self.payload.next_id += 1

        self._save()
        
        return credential

    def get_options_platform(self) -> list[str]:
        platforms = set()
        for credential in self.payload.entries:
            platforms.add(credential.plataform)
        return list(platforms)

    def get_credential(self, option: str) -> CredentialEntry | None:
        credential_found = []

        for credential in self.payload.entries:
            if credential.plataform.lower() == option.lower():
                credential_found.append(credential)
        return credential_found

    def display_credentials(self, credentials: list[CredentialEntry]) -> None:
        if not credentials:
            print("No credentials found.")
            return

        for credential in credentials:
            print(f'| ID: {credential.id}\n| Platform: {credential.plataform}\n| Login: {credential.login}\n| Password: {credential.password}\n| Link: {credential.link}')
            print("-" * 35)

    def update_password(self, credential_id: int, new_password: str) -> CredentialEntry:
        for index, credential in enumerate(self.payload.entries):
            if credential.id == credential_id:
                updated = dataclasses.replace(
                    credential,
                    password=new_password,
                    updated_at=int(time.time()),
                )
                self.payload.entries[index] = updated
                self._save()
                return updated
        raise KeyError(f"credencial {credential_id} não encontrada")
 
    def remove_credential(self, credential_id: int) -> None:
        before = len(self.payload.entries)
        self.payload.entries = [
            c for c in self.payload.entries if c.id != credential_id
        ]
        if len(self.payload.entries) == before:
            raise KeyError(f"credencial {credential_id} não encontrada")
        self._save()
 
    def _save(self) -> None:
        self.header = self.repository.save(self.header, self.payload, self.dek)
 
