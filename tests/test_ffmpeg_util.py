from sonicmatch.ffmpeg_util import format_command


def test_format_command_quotes_argument_with_space_without_slash():
    assert format_command(["ffmpeg", "-i", "my clip.mp4"]) == "ffmpeg -i 'my clip.mp4'"


def test_format_command_escapes_single_quote():
    assert format_command(["ffmpeg", "-i", "Bob's clip.mp4"]) == "ffmpeg -i 'Bob'\\''s clip.mp4'"


def test_format_command_leaves_plain_arguments_bare():
    assert format_command(["ffmpeg", "-y", "-c:v", "libx264", "-crf", "23"]) == "ffmpeg -y -c:v libx264 -crf 23"


def test_format_command_quotes_empty_argument():
    assert format_command(["ffmpeg", ""]) == "ffmpeg ''"
