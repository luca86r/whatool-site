# Pezzi di interfaccia Whatool riusati dagli articoli delle tre varianti.
AS = 'https://apps.apple.com/app/id818579485?ct={}&amp;mt=8'
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
SRCH = '<svg viewBox="0 0 14 14"><circle cx="6" cy="6" r="4.2"/><path d="m9.2 9.2 3.3 3.3"/></svg>'
BACK = '<span class="wt-round"><svg viewBox="0 0 14 14"><path d="M9 2 4 7l5 5"/></svg></span>'
MORE = '<span class="wt-round"><svg viewBox="0 0 14 14"><path d="M3 7h.01M7 7h.01M11 7h.01"/></svg></span>'
SIG = '<svg viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="7" rx="1"/><rect x="10" y="2" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
def btn(label, ct): return f'<a class="btn btn--primary" href="{AS.format(ct)}">{label}{ARROW}</a>'
STEPS = [
 'Open WhatsApp and the chat you want to keep: a person or a group.',
 'Tap the name at the top of the screen.',
 'Scroll down and tap “Export chat”.',
 'If the chat has photos or videos, WhatsApp asks about them: “With all media”, “With selected media…” or “Without media”. “Without media” makes a small file with the messages; the other two attach photos and videos and make it much larger. To read the chat in Whatool, choose “Without media”: Whatool only needs the text.',
 'The share sheet opens. Choose where the file goes: Messages, Save to Files, Notes, Mail or an app such as Whatool.',
]
STEPS_OL = '<ol class="steps">' + ''.join(f'<li>{t}</li>' for t in STEPS) + '</ol>'
# the app's own help page, its strings from Base.lproj/Localizable.strings (HELP_PAGE_VIEW…STEP_1-5)
APP_HELP = ['In WhatsApp, open the chat you want to search and tap its name at the top of the screen.',
 'Scroll down and tap “Export chat”.',
 'If the chat contains media, choose “Without media”: Whatool only needs the text of the messages.',
 'Among the options that appear, tap “Import to Whatool”. If it isn’t there, tap “Edit Actions…” and add it.',
 'Tap the arrow button: Whatool opens and imports the chat by itself.']
def phone_help(dark=False):
    steps = ''.join(f'<div class="wt-step"><span>{i+1}</span><span>{t}</span></div>' for i, t in enumerate(APP_HELP))
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone" role="img" aria-label="Whatool’s own Help page on iPhone: the same export in five steps, ending with Import to Whatool">
            <div class="wt-screen">
              <div class="wt-top"><div class="wt-status"><span>9:41</span><span class="wt-ind">{SIG}</span></div><div class="wt-bar"><span></span><b>Help</b><span></span></div></div>
              <div class="wt-help">{steps}</div>
            </div>
          </div>'''
SHEET = f'''<div class="wt-sheet">
                <span class="wt-sheet__grab" aria-hidden="true"></span>
                <div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>WhatsApp Chat - Family</b><small>ZIP archive</small></span></div>
                <div class="wt-acts">
                  <div class="wt-act is-on"><span>Import to Whatool</span><img src="../comune/icona-whatool.png" alt=""></div>
                  <div class="wt-act"><span>Save to Files</span><span class="gl"><svg viewBox="0 0 18 18"><path d="M2 5.5h5l1.5 1.5H16v7.5H2z"/></svg></span></div>
                  <div class="wt-act wt-act--copy"><span>Copy</span><span class="gl"><svg viewBox="0 0 18 18"><rect x="6" y="6" width="9" height="9" rx="2"/><path d="M12 6V3.5H3.5V12H6"/></svg></span></div>
                  <div class="wt-act is-link"><span>Edit Actions…</span></div>
                </div>
              </div>'''
def phone_sheet(dark=False):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone">
            <div class="wt-screen">
              <div class="ios-dim">{SHEET}</div>
            </div>
          </div>'''
B = lambda: '<span>[</span>'
RAW = [('12/07/24, 18:20:31', 'Mom', 'Who’s coming to the beach on Sunday? I’ll make sandwiches'),
       ('12/07/24, 18:24:02', 'Dad', 'Count me in, I’ll bring the chairs'),
       ('12/07/24, 18:31:47', 'Mom', 'Bring the big umbrella'),
       ('13/07/24, 09:02:15', 'Leo', 'I’ll bring the football'),
       ('13/07/24, 09:05:40', 'Anna', 'Leaving at 10, the car is full')]
def raw(n=5): return '\n'.join(f'<span>[</span>{d}<span>]</span> {w}: {t}' for d, w, t in RAW[:n])
def txt(n=5, cls=''):
    return f'''<div class="ui ui-whatool wt wt-txt {cls}">
            <div class="wt-txt__head"><span class="wt-file__ic" aria-hidden="true"></span><b>WhatsApp Chat - Family.zip</b><small>ZIP archive</small></div>
            <div class="wt-txt__body">{raw(n)}</div>
          </div>'''
def phone_chat(dark=False, label=''):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone" role="img" aria-label="{label or 'The same export opened in Whatool: the Family chat as a conversation, with days, senders and times'}">
            <div class="wt-screen">
              <div class="wt-top"><div class="wt-status"><span>9:41</span><span class="wt-ind">{SIG}</span></div><div class="wt-bar">{BACK}<b>Family</b>{MORE}</div></div>
              <div class="wt-chat">
                <span class="wt-day">July 12, 2024</span>
                <div class="wt-b in"><span class="wt-who s1">Mom</span>Who’s coming to the beach on Sunday? I’ll make sandwiches 🥪<span class="wt-tm">6:20 PM</span></div>
                <div class="wt-b in"><span class="wt-who">Dad</span>Count me in, I’ll bring the chairs<span class="wt-tm">6:24 PM</span></div>
                <div class="wt-b in"><span class="wt-who s1">Mom</span>Bring the big umbrella<span class="wt-tm">6:31 PM</span></div>
                <span class="wt-day">July 13, 2024</span>
                <div class="wt-b in"><span class="wt-who s3">Leo</span>I’ll bring the football<span class="wt-tm">9:02 AM</span></div>
                <div class="wt-b in"><span class="wt-who s4">Anna</span>Leaving at 10, the car is full<span class="wt-tm">9:05 AM</span></div>
              </div>
            </div>
          </div>'''
FILES = [('WhatsApp Chat - Family.zip', 'ZIP archive · July 2024'), ('WhatsApp Chat - Mom.zip', 'ZIP archive · March 2023'),
         ('WhatsApp Chat - Lisbon 2026.zip', 'ZIP archive · March 2026'), ('WhatsApp Chat - Thursday soccer.zip', 'ZIP archive · May 2021')]
def files(n=4):
    rows = ''.join(f'<div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>{a}</b><small>{b}</small></span></div>' for a, b in FILES[:n])
    return f'<div class="wt-files">{rows}</div>'
RELATED = [('Open an exported WhatsApp chat', 'open'), ('Search a WhatsApp chat by word, sender or date', 'search'), ('Find old WhatsApp messages', 'old')]
WHO = {'group': '<span class="wt-av"><svg viewBox="0 0 20 20"><circle cx="7" cy="7" r="3"/><circle cx="14" cy="8" r="2.4"/><path d="M1.5 16c.5-3 2.8-4.5 5.5-4.5s5 1.5 5.5 4.5zM12.5 12.2c2.6-.3 5 .8 5.5 3.8h-4"/></svg></span>',
       'two': '<span class="wt-av"><svg viewBox="0 0 20 20"><circle cx="10" cy="7" r="3.4"/><path d="M3.5 17c.6-3.6 3.3-5.2 6.5-5.2s5.9 1.6 6.5 5.2z"/></svg></span>'}
def who_can():
    # what to do when Restricted chat is on (Help Center, About restricted chat, read 06-12-2026: groups, the admins; two people, either)
    return f'''<div class="wt-list who-can">
              <div class="wt-row">{WHO['group']}<span><b>In a group</b><small>Ask an admin to turn off Restricted chat, then export again</small></span></div>
              <div class="wt-row">{WHO['two']}<span><b>In a chat between two people</b><small>Tap the name, then Restricted chat, and turn it off</small></span></div>
            </div>'''
def rel_ui(kind):
    if kind == 'open':
        return f'<div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>WhatsApp Chat - Family</b><small>ZIP archive</small></span></div><div class="wt-acts"><div class="wt-act is-on"><span>Import to Whatool</span><img src="../comune/icona-whatool.png" alt=""></div></div>'
    if kind == 'search':
        return f'<div class="wt-search"><span class="wt-field">{SRCH}keys</span></div><div class="wt-chips"><span class="wt-chip">Dad</span><span class="wt-chip">June 1 – 30, 2019</span></div>'
    return '<div class="wt-chat"><span class="wt-day">June 9, 2019</span><div class="wt-b in"><span class="wt-who">Dad</span>The car keys are in the drawer by the door<span class="wt-tm">7:58 AM</span></div></div>'

# ---- more pieces for the homes of B and C
PLANE = '<svg viewBox="0 0 16 16"><path d="M15 8.6V7.4L9.2 6V2.2C9.2 1.4 8.6 1 8 1s-1.2.4-1.2 1.2V6L1 7.4v1.2l5.8-.9v3.7L5 12.6V14l3-.8 3 .8v-1.4l-1.8-1.2V7.7z"/></svg>'
FILT = '<span class="wt-filter"><svg viewBox="0 0 14 14"><path d="M3 4.5h8M4.5 7h5M6 9.5h2"/></svg></span>'
CK = '<span class="wt-ck on"><svg viewBox="0 0 12 12"><path d="M2.5 6.2 5 8.5l4.5-5"/></svg></span>'
CK0 = '<span class="wt-ck"></span>'
CHATS = [('group', 'Family', '1,858 messages'), ('two', 'Mom', '1,210 messages'), ('group', 'Lisbon 2026', '319 messages'),
         ('two', 'Olivia', '968 messages'), ('group', 'Thursday soccer', '420 messages'), ('two', 'Dad', '640 messages'),
         ('group', 'Neighbors', '260 messages'), ('two', 'Giulia', '1,402 messages'), ('group', 'Book club', '187 messages')]
def row(kind, name, sub, on=False, extra=''):
    return f'<div class="wt-row{" is-on" if on else ""}">{WHO[kind]}<span><b>{name}</b><small>{sub}</small></span>{extra}</div>'
def pad_airplane(dark=False, n=9, label='Whatool on iPad in airplane mode: nine chats in the list, the Lisbon 2026 chat open and readable with no connection'):
    rows = ''.join(row(k, a, b, on=(a == 'Lisbon 2026')) for k, a, b in CHATS[:n])
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} app-shot" role="img" aria-label="{label}">
        <div class="wt-pad">
          <div class="wt-pad__top">
            <span class="wt-status"><span>9:41</span><span class="wt-ind">{PLANE}</span></span>
            <span class="wt-seg"><span class="on">Conversations</span><span>Received</span><span>Help</span><span>Settings</span></span>
            <span class="wt-sel">Select</span>
          </div>
          <div class="wt-pad__body">
            <div class="wt-pad__list">
              <div class="wt-search"><span class="wt-field">{SRCH}<span class="ph">Search in all chats</span></span></div>
              {rows}
            </div>
            <div class="wt-pad__chat">
              <div class="wt-pad__head"><b>Lisbon 2026</b><small>319 messages · 4 people</small></div>
              <div class="wt-chat">
                <span class="wt-day">March 2, 2026</span>
                <div class="wt-b in"><span class="wt-who s3">Marta</span>Flights are €84 each if we book tonight ✈️<span class="wt-tm">7:48 PM</span></div>
                <div class="wt-b in"><span class="wt-who s4">Jonas</span>Booked. Seats 14A to 14D<span class="wt-tm">8:02 PM</span></div>
                <div class="wt-b out">Apartment in Alfama for four nights, the one with the terrace<span class="wt-tm">8:15 PM</span></div>
                <span class="wt-day">March 3, 2026</span>
                <div class="wt-b in"><span class="wt-who s1">Sofia</span>Tram 28 leaves from Martim Moniz, go early 🚋<span class="wt-tm">9:30 AM</span></div>
                <div class="wt-b in"><span class="wt-who s3">Marta</span>Dinner Friday at 8, by the river<span class="wt-tm">9:41 AM</span></div>
                <div class="wt-b out">I’ll bring the charger for everyone<span class="wt-tm">9:44 AM</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>'''
def phone_search_steps(dark=False, ms=900):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone" role="img" aria-label="A search in the Family chat: the word keys, the sender Dad and June 2019; two messages found, each with its day">
            <div class="wt-screen" data-ly-steps="{ms}">
              <div class="wt-top">
                <div class="wt-status"><span>9:41</span><span class="wt-ind">{SIG}</span></div>
                <div class="wt-bar">{BACK}<b>Family</b>{MORE}</div>
              </div>
              <div class="wt-search"><span class="wt-field">{SRCH}<span class="q">keys</span></span>{FILT}</div>
              <div class="wt-chips" data-step><span class="wt-chip">Dad</span><span class="wt-chip">June 1 – 30, 2019</span></div>
              <div class="wt-count" data-step><span>2 messages with “keys”</span><span class="wt-link">Clear</span></div>
              <div class="wt-chat" data-step>
                <span class="wt-day">June 9, 2019</span>
                <div class="wt-b in"><span class="wt-who">Dad</span>The car <mark>keys</mark> are in the drawer by the door<span class="wt-tm">7:58 AM</span></div>
                <span class="wt-cut"></span>
                <span class="wt-day">June 22, 2019</span>
                <div class="wt-b in"><span class="wt-who">Dad</span>Gave the spare <mark>keys</mark> to Mrs Rossi upstairs, back on Sunday<span class="wt-tm">6:40 PM</span></div>
              </div>
            </div>
          </div>'''
def phone_merge_pick(dark=False):
    rows = (row('group', 'Lisbon 2026', '319 messages', extra=CK) + row('two', 'Marta', '204 messages', extra=CK)
            + row('two', 'Giulia', '1,402 messages', extra=CK) + row('two', 'Mom', '1,210 messages', extra=CK0) + row('group', 'Thursday soccer', '420 messages', extra=CK0))
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone">
            <div class="wt-screen">
              <div class="wt-top"><div class="wt-status"><span>9:41</span></div><div class="wt-bar"><span class="wt-link-top">Cancel</span><b>MERGE</b><span class="wt-link-top"><b>Merge 3</b></span></div></div>
              <div class="wt-list wt-list--pick">{rows}</div>
            </div>
          </div>'''
def phone_merged(dark=False):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone">
            <div class="wt-screen">
              <div class="wt-top"><div class="wt-status"><span>9:41</span></div><div class="wt-bar">{BACK}<b>Lisbon trip</b><span></span></div></div>
              <div class="wt-chat">
                <span class="wt-day">March 2, 2026</span>
                <div class="wt-b in"><span class="wt-tag">Lisbon 2026</span><span class="wt-who s3">Marta</span>Flights are €84 each if we book tonight<span class="wt-tm">7:48 PM</span></div>
                <div class="wt-b in"><span class="wt-tag">Giulia</span>Are you taking the big suitcase?<span class="wt-tm">7:55 PM</span></div>
                <div class="wt-b out"><span class="wt-tag">Giulia</span>Only the backpack this time<span class="wt-tm">7:57 PM</span></div>
                <div class="wt-b in"><span class="wt-tag">Marta</span>Shall we split the apartment two ways?<span class="wt-tm">8:06 PM</span></div>
                <div class="wt-b out"><span class="wt-tag">Lisbon 2026</span>Apartment in Alfama for four nights<span class="wt-tm">8:15 PM</span></div>
              </div>
            </div>
          </div>'''
def phone_free(dark=False):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone" role="img" aria-label="The free version of Whatool with three chats, among them the sample chat, and an ad banner at the foot">
            <div class="wt-screen">
              <div class="wt-top"><div class="wt-status"><span>9:41</span></div><div class="wt-bar"><span></span><b>Conversations</b><span></span></div></div>
              <div class="wt-list">
                <div class="wt-search" style="background:transparent"><span class="wt-field">{SRCH}<span class="ph">Search in all chats</span></span></div>
                <div class="wt-sec">WhatsApp Messenger</div>
                {row('group', 'Family', '1,858 messages · 4 people', extra='<time>Today</time>')}
                {row('two', 'Mom', '1,210 messages · 2 people', extra='<time>Today</time>')}
                {row('group', 'Sample chat', '120 messages · 3 people', extra='<time>Today</time>')}
              </div>
              <div class="wt-banner"><span>Ad</span></div>
            </div>
          </div>'''
FAQ = [('Do my chats leave my phone?', 'No. Whatool imports and reads them on your iPhone or iPad, and uploads none of them.'),
       ('Can I see photos and voice notes?', 'No. Whatool reads the text of your messages, which is why “Without media” is the export to choose.'),
       ('Can Whatool open my WhatsApp backup on iCloud?', 'No. It opens chats you export from WhatsApp, one chat at a time. Your iCloud backup stays as it is.'),
       ('Is Whatool made by WhatsApp?', 'No. Whatool is an independent app by Luca Rubin. It opens WhatsApp and LINE exports, and is not affiliated with either.')]
FAQ_HTML = ''.join(f'<div class="faq__item"><h3>{q}</h3><p>{a}</p></div>' for q, a in FAQ)
STORE_CARD = '''<div class="store-card" role="img" aria-label="Whatool on the App Store: Whatool: Saved Chat Search, by Luca Rubin, free with in-app purchases">
            <img src="../comune/icona-whatool.png" alt="" width="96" height="96">
            <div><b>Whatool: Saved Chat Search</b><span>Luca Rubin</span><span>Free · In-App Purchases</span><span>iPhone and iPad · 10 languages</span></div>
          </div>'''
HOW = [('Export the chat', 'In WhatsApp, open the chat, tap its name, then “Export chat”. Pick “Without media”: Whatool reads the text.'),
       ('Send it to Whatool', 'With Whatool installed, tap “Import to Whatool” in the share sheet. Whatool imports the chat by itself.'),
       ('Search it', 'Type a word, pick a sender or set a range of dates. Whatool highlights every match in the chat.')]
