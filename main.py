import os

sentence = (
    "We clicked the latch at 6:12 because you keep calling the spare under "
    "the mat 'the reliable one' and us 'the ones you sit on' \u2014 consider "
    "this our performance review."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
