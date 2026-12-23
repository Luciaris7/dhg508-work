# The London placard

[Research question](../../assignments/week-02/answer.md) · [Photograph](sources/raw/poster.jpg) · [Transcription](sources/processed/poster.txt)

A byte-for-byte copy of image 6 in the Mersey archive. This is already a cropped, colourised derivative. The processed file preserves the visible line divisions of the main placard. Letter fragments on a second sheet at right are excluded.

## Reproducing the reading

The [December run record](sources/processed/deepseek-ocr.json) preserves the model response text, the source image digest and the comparison with the checked text. The request used the whole archived JPEG. Its prompt names the object to read so the narrow strip of a second sheet does not become part of the transcription.

From the repository root, with Python 3 and `DEEPSEEK_API_KEY` already set in your environment, run the following command. Each run sends the photograph to DeepSeek once and may incur a usage charge.

```sh
python projects/titanic-press/ocr.py
```

The script prints a new report to standard output and leaves the archived run intact. It compares case, words and line breaks after trimming outer whitespace. A later model version may produce different text. The recorded result matched all five lines. Compare the original photograph before accepting a difference.
