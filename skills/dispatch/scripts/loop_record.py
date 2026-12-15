"""Read the latest value of each field in a dispatch loop.md record."""
import re


def fields(text):
    return dict(re.findall(r'^- ([\w ]+): (.+)$', text, re.M))
