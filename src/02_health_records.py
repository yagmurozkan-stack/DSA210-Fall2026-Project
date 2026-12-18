"""
Step 2 - Take the records I need out of my Apple Health export.

Input : data/raw/apple_health_export/export.xml   (about 420 MB, PRIVATE, not on GitHub)
Output: data/interim/health_records.csv           (one row per record, PRIVATE)

The export is one huge text file. Every measurement is one line that looks like this:
  <Record type="HKQuantityTypeIdentifierStepCount" sourceName="..." startDate="2026-10-02 13:54:10 +0300"
          endDate="2026-10-02 14:01:33 +0300" value="412"/>

The file is too big to open in Excel, so I read it line by line (like in Recitation 1)
and keep only three kinds of records: steps, headphone sound level and walking speed.
"""

TYPES = {
    "HKQuantityTypeIdentifierStepCount": "steps",
    "HKQuantityTypeIdentifierHeadphoneAudioExposure": "headphone",
    "HKQuantityTypeIdentifierWalkingSpeed": "walking_speed",
}


def get_value(line, name):
    """Return the text between name=" and the next quote. Example: get_value(line, "value") -> "412" """
    part = line.split(name + '="')[1]
    return part.split('"')[0]


count = 0
with open("data/raw/apple_health_export/export.xml", "r", encoding="utf-8") as f, \
     open("data/interim/health_records.csv", "w", encoding="utf-8") as out:
    out.write("kind,source,start,end,hour,value\n")
    for line in f:
        if "<Record" not in line:
            continue
        record_type = get_value(line, "type")
        if record_type not in TYPES:
            continue
        kind = TYPES[record_type]
        source = get_value(line, "sourceName").replace(",", " ")
        start = get_value(line, "startDate")[:19]   # "2026-10-02 13:54:10" (drop the time zone)
        end = get_value(line, "endDate")[:19]
        hour = int(start[11:13])                     # "13" -> 13
        value = get_value(line, "value")
        out.write(f"{kind},{source},{start},{end},{hour},{value}\n")
        count += 1

print(count, "records saved")

