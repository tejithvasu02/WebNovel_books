# Arc 1 Generator: Chapters 1-40
import os, re
from chapter_catalog import CHAPTER_TITLES

CHAPTERS_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\chapters"

BANNED_WORDS = [
    'concussive', 'kinetic', 'pneumatic', 'hydraulic', 'titanic',
    'colossal', 'suffocating', 'fathomless', 'abyss', 'incandescent',
    'vulcanized', 'palpable', 'tapestry', 'symphony', 'testament',
    'supersonic', 'thermonuclear', 'microscopic', 'monomolecular',
    'in a fraction of a second', 'massive'
]

def check_banned(text, ch_num):
    for b in BANNED_WORDS:
        if ' ' in b:
            m = re.findall(re.escape(b), text, re.I)
        else:
            m = re.findall(r'\b' + b + r'\b', text, re.I)
        if m:
            raise ValueError(f"Chapter {ch_num} contains banned word '{b}'!")

# We will define each chapter's custom story data in a structured dictionary.
# Each entry contains the full prose composed of multiple rich paragraphs.
