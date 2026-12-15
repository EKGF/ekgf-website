GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/apex

.PHONY: apex-preview
apex-preview:
	$(GRAPHARCH) publication build-site --strict=error \
		--source . --definitions .grapharch/apex.ttl \
		--project urn:ekgf:apex --target urn:ekgf:apex:site \
		--output-root "$(OUTPUT_ROOT)"
