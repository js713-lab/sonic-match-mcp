"""Quoting of rendered ffmpeg commands (issue #15).

Pure Python — no ffmpeg invocation.
"""

from __future__ import annotations

from sonicmatch.ffmpeg_util import format_ffmpeg_command, quote_ffmpeg_arg


def test_quotes_arg_with_space():
    assert quote_ffmpeg_arg("my clip.mp4") == "'my clip.mp4'"


def test_quotes_arg_with_single_quote():
    # Embedded single quotes use the existing '\'' escape.
    assert quote_ffmpeg_arg("it's clip.mp4") == "'it'\\''s clip.mp4'"


def test_quotes_arg_with_double_quote():
    assert quote_ffmpeg_arg('say "hi".mp4') == '\'say "hi".mp4\''


def test_leaves_plain_args_unquoted():
    assert quote_ffmpeg_arg("ffmpeg") == "ffmpeg"
    assert quote_ffmpeg_arg("-y") == "-y"
    assert quote_ffmpeg_arg("libx264") == "libx264"
    assert quote_ffmpeg_arg("out.mp4") == "out.mp4"


def test_still_quotes_slash_paths():
    assert quote_ffmpeg_arg("dir/clip.mp4") == "'dir/clip.mp4'"


def test_format_ffmpeg_command_quotes_space_and_quote():
    cmd = ["ffmpeg", "-y", "-i", "my clip.mp4", "-i", "it's clip.mp4", "-c:v", "libx264", "out.mp4"]
    assert format_ffmpeg_command(cmd) == (
        "ffmpeg -y -i 'my clip.mp4' -i 'it'\\''s clip.mp4' -c:v libx264 out.mp4"
    )
