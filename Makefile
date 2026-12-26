GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/apex

.PHONY: apex-preview
apex-preview:
	$(GRAPHARCH) build --strict --output "$(OUTPUT_ROOT)"
