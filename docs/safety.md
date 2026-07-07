# Safety

## Never commit

- `.env` files
- OAuth tokens
- YouTube token files
- cookies
- private keys
- raw provider logs containing request/response payloads
- paid fonts or licensed media that cannot be redistributed
- private family photos or personal data

## Prompt safety

Generated stills and I2V clips for captioned Shorts should be text-free. Keep visible text in the renderer layer, not the image provider layer.

For educational/history content:

- do not invent sources
- cite or record source notes before public upload
- avoid graphic detail when a family-friendly version is possible
- preserve uncertainty instead of overstating facts

## Upload safety

This template does not upload. If you add upload code, keep it behind:

1. explicit human confirmation,
2. pre-upload QC,
3. privacy defaulting to `private`,
4. read-back verification from the platform API.
