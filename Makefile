GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/apex

.PHONY: apex-preview
apex-preview:
	$(GRAPHARCH) publication build-site --strict=warning \
		--source . --definitions .grapharch/apex.ttl \
		--project urn:ekgf:apex --target urn:ekgf:apex:site \
		--output-root "$(OUTPUT_ROOT)"
	cat .grapharch/apex.css >> "$(OUTPUT_ROOT)/site/style.css"
	mkdir -p "$(OUTPUT_ROOT)/site/brand"
	cp public/ekgf-logo-symbol.svg "$(OUTPUT_ROOT)/site/brand/"
