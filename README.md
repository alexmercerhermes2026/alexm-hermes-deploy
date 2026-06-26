# Hermes deployment

Ansible deployment kit for a small Ubuntu host running:

- Hermes Agent gateway + cron
- optional self-hosted Firecrawl
- optional Hindsight memory service
- optional encrypted Restic backups

Default is safe: Firecrawl and Hindsight are disabled until you opt in. This matters on small EC2 boxes. Firecrawl can eat 2GB+ RAM.

## Quick start

```bash
cd ansible
cp inventory.example.ini inventory.ini
# edit inventory.ini target host

cp group_vars/secrets.example.yml group_vars/secrets.yml
ansible-vault encrypt group_vars/secrets.yml

ansible-galaxy collection install -r requirements.yml
ansible-playbook -i inventory.ini playbook.yml --check --diff --ask-vault-pass
ansible-playbook -i inventory.ini playbook.yml --ask-vault-pass
```

## Required target

Ubuntu 22.04/24.04 host with SSH access and sudo.

## Secrets

Do **not** commit real secrets. Use `group_vars/secrets.yml` encrypted with ansible-vault, or pass values via extra-vars.

Common variables:

```yaml
hermes_model_provider: openrouter
hermes_model_default: openai/gpt-4.1-mini
hermes_model_api_key: "..."
telegram_bot_token: "..."
telegram_home_chat_id: "..."

# Optional Hindsight
hindsight_llm_api_key: "..."

# Optional backups
restic_password: "..."
restic_repository: "s3:s3.amazonaws.com/my-bucket/hermes/host"
```

## Manual verification on target

```bash
hermes --version
hermes gateway status || systemctl --user status hermes-gateway --no-pager
curl -fsS http://127.0.0.1:3002/        # if Firecrawl enabled
curl -fsS http://127.0.0.1:8888/        # if Hindsight enabled
restic snapshots                         # if backups enabled
```

## Safety notes

- `enable_firecrawl: false` by default. Enable only if host has enough RAM/disk.
- Firecrawl uses prebuilt images, not local Docker builds.
- Hermes install uses the official install script from current docs: `https://hermes-agent.nousresearch.com/install.sh`.
- Gateway install uses `hermes gateway install`, so service shape follows Hermes upstream.
