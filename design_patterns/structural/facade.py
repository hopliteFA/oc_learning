"""
Facade Pattern

Provides a unified interface to a set of interfaces in a subsystem.
Facade defines a higher-level interface that makes the subsystem easier to use.

Use when:
- You want to provide a simple interface to a complex subsystem
- There are many dependencies between clients and implementation classes
- You want to layer your subsystems

Pythonic: Simple function wrappers, module-level functions
"""

from __future__ import annotations


class VideoFile:
    def __init__(self, filename: str) -> None:
        self.filename = filename
        self.codec_type = self._extract_codec(filename)

    def _extract_codec(self, filename: str) -> str:
        return "mp4" if filename.endswith(".mp4") else "unknown"


class CodecFactory:
    @staticmethod
    def extract(file: VideoFile) -> str:
        return file.codec_type


class AudioMixer:
    def fix(self, result: str) -> str:
        return f"{result}[audio_fixed]"


class VideoConverter:
    """Facade - provides simple interface to complex video conversion."""

    def convert(self, filename: str, format: str) -> str:
        file = VideoFile(filename)
        codec = CodecFactory.extract(file)

        if format == "mp4":
            result = f"converted_{filename}"
        else:
            result = "unknown_format"

        audio = AudioMixer()
        result = audio.fix(result)

        return f"VideoConverter: {filename} -> {result} (codec: {codec})"


class CPU:
    def freeze(self) -> None:
        print("  CPU: Freezing processor")

    def jump(self, position: int) -> None:
        print(f"  CPU: Jumping to {position}")

    def execute(self) -> None:
        print("  CPU: Executing instructions")


class Memory:
    def load(self, position: int, data: bytes) -> None:
        print(f"  Memory: Loading {len(data)} bytes at position {position}")


class HardDrive:
    def read(self, sector: int, size: int) -> bytes:
        print(f"  HardDrive: Reading sector {sector}")
        return b"boot_data"


class Computer:
    """
    Facade for computer startup.
    Hides complexity of CPU, Memory, and HardDrive interactions.
    """

    def __init__(self) -> None:
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()

    def start(self) -> str:
        self.cpu.freeze()
        self.memory.load(0, self.hard_drive.read(0, 1024))
        self.cpu.jump(0)
        self.cpu.execute()
        return "Computer started"


if __name__ == "__main__":
    print("=== Video Converter Facade ===")
    converter = VideoConverter()
    result = converter.convert("movie.ogg", "mp4")
    print(f"  {result}")

    print("\n=== Computer Startup Facade ===")
    computer = Computer()
    computer.start()
