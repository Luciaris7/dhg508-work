# What did the London placard actually claim?

**Question.** Did the *Evening News* advertisement photographed on 16 April 1912 give London readers a death toll for the Titanic?

**Answer.** The placard says “GREAT LOSS OF LIFE” without a figure. It advertised the scale of the disaster. It tells us little about what the paper printed inside or what an individual Londoner already knew.

**The photograph.** [The surviving crop](../../projects/titanic-press/sources/raw/poster.jpg) shows a vendor with an *Evening News* placard. The [catalogue](https://commons.wikimedia.org/wiki/File:Titanic_paperboy_crop.jpg) supplies the date and London location. The photograph itself supplies the wording. Its later colourisation makes the ink colour unreliable. Only a narrow strip of another sheet is visible at right.

**The inquiry.** In the [1912 formal investigation](https://www.gutenberg.org/ebooks/39415), the opening description of the case records 1,490 lives lost ([local transcript, lines 153–165](../../week3&4/sources/raw/british-inquiry-1912-loss-of-steamship-titanic.txt#L153-L165)). This is the inquiry’s later figure. Reading it back into an advertisement from April would erase a real difference between the sources. The report cannot date the first publication of a numerical estimate.

**OCR and check.** This December reconstruction used ChatGPT vision for an initial reading. On 23 December 2026 a separate [DeepSeek Flash run](../../projects/titanic-press/sources/processed/deepseek-ocr.json) read the photograph through the [vision API](https://api-docs.deepseek.com/guides/vision/). The [script](../../projects/titanic-press/ocr.py) supplied the image and asked for the main placard without quoting any expected words. All five lines matched the [checked transcription](../../projects/titanic-press/sources/processed/poster.txt), including the small imprint.

Two details mattered when checking the image. A rule beneath LIFE separates the headline from the newspaper name. The vertical letters at right belong to another sheet and cannot complete the main headline. The legible placard contains no number. No second OCR provider was needed.

[Open questions](../../questions.md#week-2)
