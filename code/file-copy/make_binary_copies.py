# make_binary_copies.py

def copy_binary_file(source, dest, buffer_size = 4096):
    """
    Copy a file byte-for-byte using binary mode and chunked I/O.

    Args:
        source: Path to the source file.
        dest: Path to the destination file (will be overwritten).
        buffer_size: Number of bytes to read per chunk.

    Returns:
        The total number of bytes copied.

    Raises:
        FileNotFoundError: If the source file does not exist.
        PermissionError: If the program lacks permission to read/write.
        OSError: For other file I/O errors.
        ValueError: If buffer_size is not a positive integer.
        TypeError: If buffer_size is not int-like.
    """
    
    # EAFP for "is it an int and > 0?" (try it, then handle failures)
    try:
        buffer_size = int(buffer_size)
        if buffer_size <= 0:
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError("buffer_size must be a positive integer")

    total_bytes = 0

    try:
        with open(source, "rb") as fin, open(dest, "wb") as fout:
            while True:
                chunk = fin.read(buffer_size)
                if chunk == b"":  # EOF
                    break
                fout.write(chunk)
                total_bytes += len(chunk)
    
    except FileNotFoundError:
        print(f"Error: Source file '{source}' was not found")
        return 0

    except PermissionError as e:
        print("Error: Permission denied when accessing file.")
        return 0

    except OSError as e:
        print(f"I/O Error: {e}")
        return 0

    return total_bytes


if __name__ == "__main__":
    src = "starry_night_van_gogh.jpg"
    dst = "starry_night_van_gogh_copy.jpg"
    copied = copy_binary_file(src, dst)
    print(f"Copied {copied} bytes from {src} to {dst}")
