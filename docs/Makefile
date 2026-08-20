SPHINXOPTS ?= --keep-going
SPHINXBUILD ?= sphinx-build
SPHINXAPIDOC ?= sphinx-apidoc
SOURCEDIR = source
BUILDDIR = _build
APIDIR = $(SOURCEDIR)/api
PACKAGEDIR = ../src/TornAPIWrapper
PACKAGEEXCLUDES = ../src/TornAPIWrapper.egg-info

.PHONY: help clean api html

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)

clean:
	rm -rf "$(BUILDDIR)"
	rm -rf "$(APIDIR)"

api:
	rm -rf "$(APIDIR)"
	@$(SPHINXAPIDOC) --force --module-first --separate --output-dir "$(APIDIR)" "$(PACKAGEDIR)" "$(PACKAGEEXCLUDES)"

html: api
	@$(SPHINXBUILD) -M html "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)
