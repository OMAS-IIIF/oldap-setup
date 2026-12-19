.PHONY: deploy-home soft-reset-home deploy-vm show-versions latest-api latest-app latest-fasnacht latest-harvesters check-auth-secrets test-deployment-config

# Jena staging only. These inputs contain private keys and stay outside Git.
# No dependency on missing frontend sibling checkouts in OLDAP-Jena.
JENA_VARS ?= $(HOME)/ProgDev/OLDAP/auth/jena-candidate.yml
.PHONY: prepare-jena-home prepare-jena-vm test-jena-deployment
prepare-jena-home prepare-jena-vm:
	@test -f "$(JENA_VARS)"
	ansible-playbook -i inventory.ini oldap-jena-prepare.yml \
		-e "@$(JENA_VARS)" $(ANSIBLE_VAULT_ARGS) \
		-l $(if $(filter prepare-jena-home,$@),oldap_home,oldap_prod) --ask-become-pass

test-jena-deployment:
	../oldap-api/.venv/bin/python -m unittest tests.test_jena_deployment tests.test_jena_activation tests.test_jena_images tests.test_jena_home_acceptance tests.test_jena_home_backup -v

API_VERSION = $(shell cd ../oldap-api; git describe --tags --abbrev=0)
APP_VERSION = $(shell cd ../oldap-app; git describe --tags --abbrev=0)
TOOLS_VERSION = $(shell cd ../oldap-tools; git describe --tags --abbrev=0)
HARVESTERS_VERSION = $(shell cd ../oldap-harvesters; poetry version -s)
FASNACHTS_VERSION = v$(shell cd ../FasnachtsPage; node -p "require('./package.json').version")
SALSAH_VERSION ?= v$(shell cd ../salsah-2; node -p "require('./package.json').version")
AUTH_SECRETS_FILE ?= $(HOME)/ProgDev/OLDAP/auth/auth.vault.yml
ANSIBLE_VAULT_ARGS ?= --ask-vault-pass

# Docker image repo (adjust to yours)
IMAGE_API = lrosenth/oldap-api
IMAGE_APP = lrosenth/oldap-app
IMAGE_HARVESTERS = lrosenth/oldap-harvesters
IMAGE_FASNACHTS = lrosenth/fasnachts-page

# Helper shell command to get latest server tag from Docker Hub
define latest_tag
	@curl -s https://hub.docker.com/v2/repositories/$(1)/tags?page_size=100 \
	| jq -r '.results[].name' \
	| grep -E '^v?[0-9]+\.[0-9]+\.[0-9]+$$' \
	| sort -V \
	| tail -1
endef

show-versions:
	@echo "Repository versions only; routine deployments use RELEASE_FILE (make show-release)."
	@echo "API-VERSION=$(API_VERSION)"
	@echo "APP-VERSION=$(APP_VERSION)"
	@echo "TOOLS-VERSION=$(TOOLS_VERSION)"
	@echo "HARVESTERS-VERSION=$(HARVESTERS_VERSION)"
	@echo "FASNACHTS-VERSION=$(FASNACHTS_VERSION)"
	@echo "SALSAH-VERSION=$(SALSAH_VERSION)"

latest-api:
	$(call latest_tag,$(IMAGE_API))

latest-app:
	$(call latest_tag,$(IMAGE_APP))

latest-fasnacht:
	$(call latest_tag,$(IMAGE_FASNACHTS))

latest-harvesters:
	$(call latest_tag,$(IMAGE_HARVESTERS))

copy-ssh-key:
	ssh-copy-id rosenth@dhlab-oldap.dhlab.unibas.ch

check-auth-secrets:
	@test -f "$(AUTH_SECRETS_FILE)" || { \
		echo "Missing authentication Vault file: $(AUTH_SECRETS_FILE)"; \
		exit 1; \
	}

test-deployment-config:
	python3 -m unittest tests/test_production_auth_config.py

# Routine Jena updates use published immutable images, never sibling HEAD guesses.
# Home has its own verified versions. An explicit RELEASE_FILE still takes priority.
RELEASE_FILE ?= $(CURDIR)/releases/$(if $(filter %-home,$@),current-home,current).json
ANSIBLE_BECOME_ARGS ?= --ask-become-pass
LEGACY_RELEASE_OVERRIDES = $(foreach var,API_VERSION APP_VERSION TOOLS_VERSION HARVESTERS_VERSION FASNACHTS_VERSION SALSAH_VERSION,$(if $(filter command,$(origin $(var))),$(var)))
.PHONY: plan-home plan-vm show-release show-release-home
show-release show-release-home:
	@python3 -m json.tool "$(RELEASE_FILE)"
plan-home plan-vm deploy-home deploy-vm:
	@test -z "$(strip $(LEGACY_RELEASE_OVERRIDES))" || { echo "Use RELEASE_FILE instead of version overrides: $(strip $(LEGACY_RELEASE_OVERRIDES))" >&2; exit 2; }
	@test -f "$(RELEASE_FILE)"
	ansible-playbook -i inventory.ini oldap-jena-update.yml \
		-e 'oldap_release_file="$(RELEASE_FILE)"' \
		-e oldap_update_apply=$(if $(filter deploy-home deploy-vm,$@),true,false) \
		-l $(if $(filter plan-home deploy-home,$@),oldap_home,oldap_prod) \
		$(ANSIBLE_BECOME_ARGS)

soft-reset-home:
	ansible-playbook -i inventory.ini oldap-playbook.yaml \
		-e oldap_reset=soft \
		-l oldap_home \
		--ask-become-pass




copy-trigs:
	cp ../oldaplib/oldaplib/ontologies/admin.trig ./files/
	cp ../oldaplib/oldaplib/ontologies/oldap.trig ./files/
	cp ../oldaplib/oldaplib/ontologies/shared.trig ./files/
	cp ../oldaplib/oldaplib/ontologies/standard/dcterms.ttl ./files/
	cp ../oldaplib/oldaplib/ontologies/standard/schemaorg.ttl ./files/
	cp ../oldaplib/oldaplib/ontologies/standard/skos.ttl ./files/

# Existing production host only. This prepares configuration and writer Redis,
# but does NOT start API/tools/harvesters or migrate model, roles or data.
# First follow docs/production-preparation.md; stop writers and verify backups.
# activate-vm: first start AFTER verified migration/operator installation. Loads
# the same Vault/Writer inputs and starts only API + both frontends (--no-deps).
# GraphDB/init jobs, media workers and the backup timer are not started by it.
# Requires bootstrap=false and all application writers still stopped.
WRITER_PRODUCTION_DIR ?= $(HOME)/ProgDev/OLDAP/auth/writer-production
.PHONY: prepare-vm activate-vm
prepare-vm activate-vm: check-auth-secrets
	@test -f "$(WRITER_PRODUCTION_DIR)/writer-secrets.yml"
	@test -f "$(WRITER_PRODUCTION_DIR)/deployment-vars.yml"
	ansible-playbook -i inventory.ini oldap-deploy.yml \
		-e "@$(AUTH_SECRETS_FILE)" $(ANSIBLE_VAULT_ARGS) \
		-e "@$(WRITER_PRODUCTION_DIR)/writer-secrets.yml" \
		-e "@$(WRITER_PRODUCTION_DIR)/deployment-vars.yml" \
		-e oldap_deploy_phase=$(if $(filter activate-vm,$@),activate,prepare) \
		-e oldap_api_tag=$(API_VERSION) -e oldap_app_tag=$(APP_VERSION) \
		-e oldap_tools_tag=$(TOOLS_VERSION) -e oldap_harvesters_tag=$(HARVESTERS_VERSION) \
		-e fasnachts_page_tag=$(FASNACHTS_VERSION) -e salsah_tag=$(SALSAH_VERSION) \
		-l oldap_prod --ask-become-pass

.PHONY: deploy-salsah-vm deploy-salsah-home install-salsah-vm install-salsah-home
deploy-salsah-vm deploy-salsah-home:
	ansible-playbook -i inventory.ini oldap-salsah-update.yml \
		-e salsah_tag=$(SALSAH_VERSION) \
		-l $(if $(filter deploy-salsah-vm,$@),oldap_prod,oldap_home) --ask-become-pass

# Explicit first-install boundary; does not provision or initialize infrastructure.
install-salsah-vm install-salsah-home:
	ansible-playbook -i inventory.ini oldap-salsah-install.yml \
		-e salsah_tag=$(SALSAH_VERSION) \
		-l $(if $(filter install-salsah-vm,$@),oldap_prod,oldap_home) --ask-become-pass

# Inputs contain existing remote config/model paths and the audited model checksum.
SWISSCOVERY_VARS ?= $(HOME)/ProgDev/OLDAP/auth/swisscovery-production.yml
.PHONY: install-swisscovery-vm
install-swisscovery-vm:
	@test -f "$(SWISSCOVERY_VARS)" || { \
		printf 'Missing Swisscovery installation inputs: %s\nSee docs/swisscovery.md or set SWISSCOVERY_VARS=/path/to/file.yml\n' "$(SWISSCOVERY_VARS)" >&2; \
		exit 1; \
	}
	ansible-playbook -i inventory.ini oldap-swisscovery-install.yml \
		-e "@$(SWISSCOVERY_VARS)" -e oldap_harvesters_tag=$(HARVESTERS_VERSION) \
		-l oldap_prod --ask-become-pass

# Opt-in weekly VM schedule; reuses installed images, secrets and backup mail transport.
.PHONY: install-harvest-schedule-vm
install-harvest-schedule-vm:
	ansible-playbook -i inventory.ini oldap-harvest-schedule-install.yml -l oldap_prod --ask-become-pass

# Explicit bundle path keeps candidate/final artifacts separate from deployment.
IMAGE_PYTHON ?= ../oldap-api/.venv/bin/python
IMAGE_BUNDLE ?=
IMAGE_COMPONENT ?= oldap-api
IMAGE_FINAL ?= false
IMAGE_RC ?= 1
IMAGE_CONSTRAINTS ?=
JENA_SERVICE_RELEASE ?=
.PHONY: image-prepare image-build image-accept image-publish check-image-bundle
check-image-bundle:
	@test -n "$(IMAGE_BUNDLE)" || { echo "Set IMAGE_BUNDLE to an absolute, private release directory." >&2; exit 2; }
	@case "$(IMAGE_BUNDLE)" in /*) ;; *) echo "IMAGE_BUNDLE must be absolute." >&2; exit 2;; esac
image-prepare: check-image-bundle
	@test "$(IMAGE_FINAL)" = true -o "$(IMAGE_FINAL)" = false
	"$(IMAGE_PYTHON)" scripts/jena-images.py prepare --bundle "$(IMAGE_BUNDLE)" \
		--component "$(IMAGE_COMPONENT)" --rc "$(IMAGE_RC)" $(if $(filter true,$(IMAGE_FINAL)),--final,) \
		$(if $(IMAGE_CONSTRAINTS),--constraints "$(IMAGE_CONSTRAINTS)",)
image-build image-publish: check-image-bundle
	"$(IMAGE_PYTHON)" scripts/jena-images.py $(patsubst image-%,%,$@) --bundle "$(IMAGE_BUNDLE)"
image-accept: check-image-bundle
	"$(IMAGE_PYTHON)" scripts/jena-images.py accept --bundle "$(IMAGE_BUNDLE)" \
		$(if $(JENA_SERVICE_RELEASE),--service-release "$(JENA_SERVICE_RELEASE)",)

# Database resets are one-way and explicit; media files/configuration are retained.
DATABASE_SYNC_BUNDLE ?=
.PHONY: database-sync-plan-local database-sync-plan-home database-sync-home
database-sync-plan-local:
	python3 scripts/sync-database.py plan --target local --bundle "$(DATABASE_SYNC_BUNDLE)"
database-sync-plan-home database-sync-home:
	@test -n "$(DATABASE_SYNC_BUNDLE)"
	ansible-playbook -i inventory.ini oldap-database-sync-home.yml -l oldap_home \
		-e 'database_sync_bundle="$(DATABASE_SYNC_BUNDLE)"' \
		-e database_sync_apply=$(if $(filter database-sync-home,$@),true,false) \
		-e database_sync_quiesced=$(if $(filter yes,$(QUIESCED)),true,false) $(ANSIBLE_BECOME_ARGS)

DATABASE_SYNC_SOURCE ?= fasnacht
DATABASE_SYNC_OUTPUT ?=
DATABASE_SYNC_DOWNLOAD ?=
.PHONY: database-sync-fetch database-sync-prepare database-sync-local
database-sync-fetch:
	@test -n "$(DATABASE_SYNC_OUTPUT)"
	python3 scripts/sync-database.py --source "$(DATABASE_SYNC_SOURCE)" fetch --output "$(DATABASE_SYNC_OUTPUT)"
database-sync-prepare:
	@test -n "$(DATABASE_SYNC_DOWNLOAD)" -a -n "$(DATABASE_SYNC_OUTPUT)"
	python3 scripts/sync-database.py --source "$(DATABASE_SYNC_SOURCE)" prepare \
		--archive "$(DATABASE_SYNC_DOWNLOAD)/api.tar" --manifest "$(DATABASE_SYNC_DOWNLOAD)/manifest.json" --output "$(DATABASE_SYNC_OUTPUT)"
database-sync-local:
	@test "$(CONFIRM)" = local -a "$(QUIESCED)" = yes -a -n "$(DATABASE_SYNC_BUNDLE)" || { echo 'Requires CONFIRM=local QUIESCED=yes and DATABASE_SYNC_BUNDLE'; exit 2; }
	python3 scripts/sync-database.py reset-local --bundle "$(DATABASE_SYNC_BUNDLE)" --confirm local --quiesced

# Full home/production release: verified service first, then the existing image-only updater.
.PHONY: plan-release-home deploy-release-home plan-release-vm deploy-release-vm
# Target-specific defaults leave image-only deployment and build targets unchanged.
# Override any path on the make command line when preparing the next release.
plan-release-home deploy-release-home: JENA_SERVICE_MANIFEST = $(CURDIR)/releases/jena-service-1.2.9.json
plan-release-home deploy-release-home: JENA_SERVICE_RELEASE = $(HOME)/Library/Application Support/OLDAP/releases/20261207-home-stack/jena-service
plan-release-vm deploy-release-vm: JENA_SERVICE_MANIFEST = $(CURDIR)/releases/jena-service-1.2.16.json
plan-release-vm deploy-release-vm: JENA_SERVICE_RELEASE = $(HOME)/Library/Application Support/OLDAP/releases/20261219-production-jena/jena-service
plan-release-home deploy-release-home plan-release-vm deploy-release-vm:
	@test -z "$(strip $(LEGACY_RELEASE_OVERRIDES))" || { echo 'Use RELEASE_FILE instead of legacy version overrides'; exit 2; }
	@test -n "$(JENA_SERVICE_RELEASE)" -a -d "$(JENA_SERVICE_RELEASE)"
	@test -n "$(JENA_SERVICE_MANIFEST)" -a -f "$(JENA_SERVICE_MANIFEST)"
	@test -f "$(RELEASE_FILE)"
	ansible-playbook -i inventory.ini oldap-jena-release.yml \
		-e 'oldap_release_file="$(RELEASE_FILE)"' \
		-e 'jena_service_source="$(JENA_SERVICE_RELEASE)"' \
		-e 'jena_service_manifest="$(JENA_SERVICE_MANIFEST)"' \
		-e oldap_release_apply=$(if $(filter deploy-release-home deploy-release-vm,$@),true,false) \
		-l $(if $(filter plan-release-vm deploy-release-vm,$@),oldap_prod,oldap_home) $(ANSIBLE_BECOME_ARGS)
