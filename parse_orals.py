#!/usr/bin/env python3
"""
Parse AAAI oral talks PDF using pdfplumber for proper table extraction.
"""
import pdfplumber
import csv
import re
from collections import defaultdict

# Column boundaries (x positions)
COL_DATE = (0, 90)
COL_SESSION = (90, 147)
COL_PAPER_ID = (147, 190)
COL_TITLE = (190, 378)
COL_AUTHORS = (378, 600)

def get_column(x):
    if x < COL_SESSION[0]:
        return 'date'
    elif x < COL_PAPER_ID[0]:
        return 'session'
    elif x < COL_TITLE[0]:
        return 'paper_id'
    elif x < COL_AUTHORS[0]:
        return 'title'
    else:
        return 'authors'

def parse_orals():
    papers = []

    # Current context
    current_date = ""
    current_time = ""
    current_session = ""
    current_room = ""
    current_paper = None
    session_complete = False
    pending_papers = []  # Papers waiting for session to be finalized

    with pdfplumber.open('/Users/andreyzharkov/Downloads/aaai/Main-track-oral-talks.pdf') as pdf:
        for page in pdf.pages:
            words = page.extract_words()

            # Group words by y position (rows), with tolerance
            rows = defaultdict(list)
            for w in words:
                y = round(w['top'] / 3) * 3  # Round to nearest 3 for tolerance
                rows[y].append(w)

            # Process rows in order
            for y in sorted(rows.keys()):
                row_words = sorted(rows[y], key=lambda w: w['x0'])

                # Group words by column
                cols = defaultdict(list)
                for w in row_words:
                    col = get_column(w['x0'])
                    cols[col].append(w['text'])

                date_text = ' '.join(cols['date'])
                session_text = ' '.join(cols['session'])
                paper_id_text = ' '.join(cols['paper_id'])
                title_text = ' '.join(cols['title'])
                author_text = ' '.join(cols['authors'])

                # Check for new session (day name in date column)
                if re.match(r'(Thursday|Friday|Saturday|Sunday)', date_text):
                    # Save current paper
                    if current_paper and current_paper['paper_id']:
                        papers.append(current_paper)
                        current_paper = None

                    # Parse date
                    dm = re.search(r'(Thursday|Friday|Saturday|Sunday),?\s*Jan', date_text)
                    if dm:
                        current_date = dm.group(1) + ", Jan"

                    # Reset session for new block
                    current_session = ""
                    current_room = ""
                    session_complete = False

                    # Start building session name
                    if session_text and session_text != 'Session':
                        current_session = session_text

                # Date continuation (day number, time)
                if re.match(r'^\d+,', date_text):
                    dm = re.search(r'^(\d+),', date_text)
                    if dm and 'Jan' in current_date:
                        current_date = current_date.split('Jan')[0] + f"Jan {dm.group(1)}"
                    tm = re.search(r'(\d+:\d+)-?', date_text)
                    if tm:
                        current_time = tm.group(1)

                if re.match(r'^\d+:\d+[ap]m', date_text, re.I):
                    tm = re.match(r'^(\d+:\d+[ap]m)', date_text, re.I)
                    if tm:
                        current_time = current_time.split('-')[0] + '-' + tm.group(1) if current_time else tm.group(1)

                # Session name or room (only if not starting a new session above)
                if session_text and not re.match(r'(Thursday|Friday|Saturday|Sunday)', date_text):
                    rm = re.match(r'(Garnet|Peridot|Tourmaline|Opal|Emerald|Topaz|Ruby|Sapphire)\s*(\d+[-–]?\d*)?', session_text)
                    if rm:
                        current_room = rm.group(0)
                        session_complete = True
                        # Finalize pending papers with complete session info
                        for pp in pending_papers:
                            pp['date'] = current_date
                            pp['time'] = current_time
                            pp['session'] = current_session
                            pp['room'] = current_room
                            papers.append(pp)
                        pending_papers = []
                        # Also update current paper if it exists
                        if current_paper:
                            current_paper['date'] = current_date
                            current_paper['time'] = current_time
                            current_paper['session'] = current_session
                            current_paper['room'] = current_room
                    elif session_text not in ('Title',):
                        # Skip room numbers that appear on their own (e.g., "207-209")
                        if re.match(r'^\d+[-–]?\d*$', session_text):
                            # This is a room number, append to current_room
                            if current_room:
                                current_room += ' ' + session_text
                        else:
                            # Continue building session name until we see room
                            if current_session:
                                current_session += ' ' + session_text
                            else:
                                current_session = session_text

                # Check for new paper (paper ID present)
                if paper_id_text and re.match(r'^\d{3,5}$', paper_id_text):
                    # Save previous paper
                    if current_paper and current_paper['paper_id']:
                        if session_complete:
                            papers.append(current_paper)
                        else:
                            pending_papers.append(current_paper)

                    current_paper = {
                        'date': current_date,
                        'time': current_time,
                        'session': current_session,  # May be incomplete
                        'room': current_room,
                        'paper_id': paper_id_text,
                        'title': title_text,
                        'authors': author_text
                    }
                elif current_paper:
                    # Continuation of current paper
                    if title_text:
                        current_paper['title'] += ' ' + title_text
                    if author_text:
                        current_paper['authors'] += ' ' + author_text

        # Save last paper
        if current_paper and current_paper['paper_id']:
            papers.append(current_paper)

    # Clean up
    for p in papers:
        p['title'] = ' '.join(p['title'].split())
        p['authors'] = ' '.join(p['authors'].split())
        p['session'] = ' '.join(p['session'].split())

        # Fix broken words in session names (e.g., "Reinforcemen t" -> "Reinforcement")
        p['session'] = re.sub(r'(\w) ([a-z]) ', r'\1\2 ', p['session'])
        p['session'] = re.sub(r'(\w) ([a-z])$', r'\1\2', p['session'])
        p['session'] = re.sub(r'- ', '-', p['session'])  # Fix "Graph- based" -> "Graph-based"

    return papers

def main():
    papers = parse_orals()

    # Write CSV
    with open('/Users/andreyzharkov/Downloads/aaai/oral_talks.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['date', 'time', 'session', 'room', 'paper_id', 'title', 'authors'])
        writer.writeheader()
        writer.writerows(papers)

    print(f"Total papers: {len(papers)}")

    from collections import Counter
    dates = Counter(p['date'] for p in papers)
    print("\nBy date:")
    for d, c in sorted(dates.items()):
        print(f"  {d}: {c}")

    sessions = Counter(p['session'] for p in papers if p['session'])
    print(f"\nUnique sessions: {len(sessions)}")
    print("\nFirst 10 sessions:")
    for s in list(sessions.keys())[:10]:
        print(f"  '{s}': {sessions[s]} papers")

    print("\nSample papers:")
    for p in papers[:5]:
        print(f"  [{p['date']}, {p['time']}] {p['session']} @ {p['room']}")
        print(f"    {p['paper_id']}: {p['title'][:60]}...")
        print()

if __name__ == '__main__':
    main()
