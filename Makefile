.PHONY: check package

check:
	python3 -B -m unittest discover -s tests -v

# Package the last commit so local drafts cannot enter either archive.
package: check
	git diff --exit-code HEAD --
	mkdir -p dist
	git archive --format=zip --prefix=meta-prompt-loop/ --output=dist/meta-prompt-loop-source.zip HEAD
	git archive --format=zip --prefix=meta-prompt-loop/ \
		--add-file=LICENSE \
		--output=dist/meta-prompt-loop.zip HEAD:skills/meta-prompt-loop
