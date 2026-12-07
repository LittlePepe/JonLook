from dataclasses import asdict, fields, MISSING
import json
from model.models import CredentialEntry, VaultPayload

SCHEMA_VERSION = 1

def payload_to_bytes(payload: VaultPayload):

    dict_payload = asdict(payload)

    return json.dumps(dict_payload, ensure_ascii=False).encode("utf-8")

def bytes_to_payload(payload_bytes):
    try:
        data = json.loads(payload_bytes.decode("utf-8"))

        if not isinstance(data, dict):
            raise ValueError("Payload error")

        schema = data.get("schema_version")
        next_id = data.get("next_id")
        entries = data.get("entries")

        if schema != SCHEMA_VERSION:
            raise ValueError("Schema error")

        if not isinstance(next_id, int) or next_id < 1:
            raise ValueError("next_id inválido.")

        if not isinstance(entries, list):
            raise ValueError("Entries inválido.")

        credentials_fields = fields(CredentialEntry)

        credentials = []
        
        for credential in entries:
            if not isinstance(credential, dict):
                raise ValueError("Credential Invalid")

            credential_data = {}

            for field in credentials_fields:
                if field.name in credential:
                    credential_data[field.name] = credential[field.name]

                elif field.default is not MISSING:
                    credential_data[field.name] = field.default

                elif field.default_factory is not MISSING:
                    credential_data[field.name] = field.default_factory()

                else:
                    raise ValueError(
                        f"Campo obrigatório ausente: {field.name}"
                    )

            credentials.append(CredentialEntry(**credential_data)) 

        return VaultPayload(
            schema_version=schema,
            next_id=next_id,
            entries=credentials
        )
    
    except (UnicodeDecodeError, json.JSONDecodeError, TypeError, ValueError) as error:
        raise ValueError(f'Falha ao reconstruir o payload: {error}') from error
        
