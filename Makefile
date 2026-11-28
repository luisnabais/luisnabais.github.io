PY?=
# Use the project's virtualenv when it exists, so no need to activate it first
PELICAN?=$(if $(wildcard $(CURDIR)/.venv/bin/pelican),$(CURDIR)/.venv/bin/pelican,pelican)
PELICANOPTS=

BASEDIR=$(CURDIR)
INPUTDIR=$(BASEDIR)/content
OUTPUTDIR=$(BASEDIR)/output
CONFFILE=$(BASEDIR)/pelicanconf.py
PUBLISHCONF=$(BASEDIR)/publishconf.py


DEBUG ?= 0
ifeq ($(DEBUG), 1)
	PELICANOPTS += -D
endif

RELATIVE ?= 0
ifeq ($(RELATIVE), 1)
	PELICANOPTS += --relative-urls
endif

SERVER ?= "0.0.0.0"

PORT ?= 0
ifneq ($(PORT), 0)
	PELICANOPTS += -p $(PORT)
endif


help:
	@echo 'Makefile for a pelican Web site                                           '
	@echo '                                                                          '
	@echo 'Usage:                                                                    '
	@echo '   make html                           (re)generate the web site          '
	@echo '   make clean                          remove the generated files         '
	@echo '   make regenerate                     regenerate files upon modification '
	@echo '   make publish                        generate using production settings '
	@echo '   make serve [PORT=8000]              serve site at http://localhost:8000'
	@echo '   make serve-global [SERVER=0.0.0.0]  serve (as root) to $(SERVER):80    '
	@echo '   make devserver [PORT=8000]          serve and regenerate together      '
	@echo '   make devserver-global               regenerate and serve on 0.0.0.0    '
	@echo '   make deploy                         push source, wait for CI, mirror   '
	@echo '   make mirror                         copy main (built by CI) to mirrors '
	@echo '                                                                          '
	@echo 'Deployment is done by CI on every push to the source branch.              '
	@echo '                                                                          '
	@echo 'Set the DEBUG variable to 1 to enable debugging, e.g. make DEBUG=1 html   '
	@echo 'Set the RELATIVE variable to 1 to enable relative urls                    '
	@echo '                                                                          '

html:
	"$(PELICAN)" "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS)

clean:
	[ ! -d "$(OUTPUTDIR)" ] || rm -rf "$(OUTPUTDIR)"

regenerate:
	"$(PELICAN)" -r "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS)

serve:
	"$(PELICAN)" -l "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS)

serve-global:
	"$(PELICAN)" -l "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS) -b $(SERVER)

devserver:
	"$(PELICAN)" -lr "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS)

devserver-global:
	"$(PELICAN)" -lr "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS) -b 0.0.0.0

publish:
	"$(PELICAN)" "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(PUBLISHCONF)" $(PELICANOPTS)

# --- Deploy and backup mirrors -----------------------------------------------
# The origin remote fetches from GitHub and pushes to GitHub plus the backup
# mirrors. CI builds the site and pushes the main branch to GitHub only.

DEPLOY_TIMEOUT ?= 600

# Push source everywhere, wait for CI to update main on GitHub, then mirror it.
deploy:
	@before=$$(git ls-remote origin refs/heads/main | cut -f1); \
	git push origin source || exit 1; \
	echo "Waiting for CI to update main (up to $(DEPLOY_TIMEOUT)s)..."; \
	elapsed=0; \
	while [ $$elapsed -lt $(DEPLOY_TIMEOUT) ]; do \
		sleep 10; elapsed=$$((elapsed + 10)); \
		now=$$(git ls-remote origin refs/heads/main | cut -f1); \
		if [ -n "$$now" ] && [ "$$now" != "$$before" ]; then \
			echo "main updated by CI after $${elapsed}s."; exit 0; \
		fi; \
	done; \
	echo "Timed out waiting for CI. Check the Actions tab on GitHub, then run 'make mirror'."; \
	exit 1
	@$(MAKE) --no-print-directory mirror

# Copy main (built by CI) from GitHub to every push URL of origin.
# Safe to run on its own, e.g. if `make deploy` stopped halfway.
mirror:
	git fetch origin
	git push origin refs/remotes/origin/main:refs/heads/main


.PHONY: html help clean regenerate serve serve-global devserver devserver-global publish deploy mirror