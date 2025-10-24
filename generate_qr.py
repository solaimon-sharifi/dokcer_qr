#!/usr/bin/env python3
"""Small QR code generator for GitHub profiles or arbitrary URLs.

Usage examples:
  python3 generate_qr.py --username octocat
  python3 generate_qr.py --url https://github.com/
  python3 generate_qr.py --url https://github.com/kaw393939 --output my_qr.png
"""
import argparse
from pathlib import Path

try:
    import qrcode
except Exception as e:
    print("Missing dependency 'qrcode'. Install with: pip install qrcode pillow")
    raise


def build_github_url(username: str) -> str:
    username = username.strip()
    return f"https://github.com/{username}"


def generate_qr(data: str, output: Path, box_size: int = 10, border: int = 4) -> None:
    qr = qrcode.QRCode(box_size=box_size, border=border)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(str(output))


def main() -> None:
    p = argparse.ArgumentParser(description="Generate a QR code for a GitHub profile or URL")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--username", "-u", help="GitHub username (e.g. octocat)")
    group.add_argument("--url", help="Full URL to encode (overrides username)")
    p.add_argument("--output", "-o", default="github_qr.png", help="Output PNG filename")
    p.add_argument("--box-size", type=int, default=10, help="QR box size (pixels)")
    p.add_argument("--border", type=int, default=4, help="QR border size (boxes)")
    args = p.parse_args()

    if args.username:
        data = build_github_url(args.username)
    else:
        data = args.url

    out_path = Path(args.output)
    generate_qr(data, out_path, box_size=args.box_size, border=args.border)
    print(f"Saved QR to {out_path} (encodes: {data})")


if __name__ == "__main__":
    main()
