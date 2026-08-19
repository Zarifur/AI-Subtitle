def format_timestamp(seconds):
    milliseconds = int((seconds % 1) * 1000)

    total_seconds = int(seconds)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"


def create_srt(segments, output_path):
    with open(output_path, "w", encoding="utf-8") as file:

        for index, segment in enumerate(segments, start=1):

            start = format_timestamp(segment.start)
            end = format_timestamp(segment.end)

            file.write(f"{index}\n")
            file.write(f"{start} --> {end}\n")
            file.write(f"{segment.text.strip()}\n\n")

    print(f"SRT subtitle created: {output_path}")