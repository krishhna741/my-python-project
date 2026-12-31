from datetime import datetime
from pathlib import Path

import streamlit as st

# All files live in one folder, so visitors can't touch anything else on the machine
WORKSPACE = Path("workspace")
WORKSPACE.mkdir(exist_ok=True)

st.set_page_config(page_title="File Desk", page_icon="🗂️", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;800&display=swap');
h1, h2, h3 { font-family: 'Bricolage Grotesque', sans-serif !important; }
.hero { background:#2447C6; border-radius:4px 22px 22px 22px; padding:28px 32px; margin-top:34px;
        position:relative; margin-bottom:24px; }
.hero::before { content:""; position:absolute; top:-22px; left:0; width:170px; height:23px;
        background:#2447C6; border-radius:14px 14px 0 0; }
.hero h1 { color:#fff; font-size:3rem; font-weight:800; margin:0; padding:0; }
.hero p { color:#DCE4FF; margin:6px 0 0; }
.stTabs [data-baseweb="tab"] { font-weight:600; padding:0 18px; }
.stButton button { border-radius:8px; font-weight:600; }
</style>
<div class="hero"><h1>File Desk</h1>
<p>Create, read, update and delete text files from your browser.</p></div>
""", unsafe_allow_html=True)


def safe_path(name):
    """Return a path inside the workspace, or None if the name isn't a plain file name."""
    name = name.strip()
    if not name or name in {".", ".."} or "/" in name or "\\" in name:
        return None
    return WORKSPACE / name


def done(message):
    """Show a message after the page refreshes, so the file list stays current."""
    st.session_state.flash = message
    st.rerun()


if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))

files = sorted(p.name for p in WORKSPACE.iterdir() if p.is_file())

with st.sidebar:
    st.header("Your files")
    st.metric("Total files", len(files))
    for f in files:
        size = (WORKSPACE / f).stat().st_size
        st.text(f"📄 {f}  ({size} bytes)")
    if not files:
        st.caption("No files yet. Create your first one.")


def pick(key):
    if not files:
        st.info("No files yet. Start in the Create tab.")
        return None
    name = st.selectbox("Choose a file", files, key=key)
    return WORKSPACE / name


create, read, update, delete = st.tabs(["➕ Create", "📖 Read", "✏️ Update", "🗑️ Delete"])

with create:
    name = st.text_input("File name", placeholder="notes.txt")
    data = st.text_area("Content", height=180, placeholder="Write something...")
    if st.button("Create file", type="primary"):
        path = safe_path(name)
        try:
            if path is None:
                st.error("Enter a file name without slashes.")
            elif path.exists():
                st.error("That name is already taken. Try another one.")
            else:
                path.write_text(data, encoding="utf-8")
                done(f"Created {path.name}")
        except OSError as err:
            st.error(f"Couldn't create the file: {err}")

with read:
    if path := pick("read"):
        try:
            content = path.read_text(encoding="utf-8")
            modified = datetime.fromtimestamp(path.stat().st_mtime)
            st.caption(f"Last changed {modified:%d %b %Y, %H:%M}. {len(content.split())} words.")
            st.code(content or "(empty file)", language=None, wrap_lines=True)
            st.download_button("Download file", content, file_name=path.name)
        except (OSError, UnicodeError) as err:
            st.error(f"Couldn't read the file: {err}")

with update:
    if path := pick("update"):
        action = st.radio("What do you want to do?", ["Rename", "Append", "Overwrite"], horizontal=True)
        try:
            if action == "Rename":
                new_name = st.text_input("New file name")
                if st.button("Rename file", type="primary"):
                    new_path = safe_path(new_name)
                    if new_path is None:
                        st.error("Enter a file name without slashes.")
                    elif new_path.exists():
                        st.error("That name is already taken. Try another one.")
                    else:
                        path.rename(new_path)
                        done(f"Renamed to {new_path.name}")
            elif action == "Append":
                extra = st.text_area("Text to add at the end")
                if st.button("Append text", type="primary"):
                    with path.open("a", encoding="utf-8") as fs:
                        fs.write("\n" + extra)
                    done(f"Added text to {path.name}")
            else:
                new_data = st.text_area("New content", value=path.read_text(encoding="utf-8"),
                                        height=200, key=f"edit_{path.name}_{path.stat().st_mtime}")
                if st.button("Save changes", type="primary"):
                    path.write_text(new_data, encoding="utf-8")
                    done(f"Saved {path.name}")
        except (OSError, UnicodeError) as err:
            st.error(f"Couldn't update the file: {err}")

with delete:
    if path := pick("delete"):
        sure = st.checkbox(f"Yes, permanently delete {path.name}", key=f"sure_{path.name}")
        if st.button("Delete file", type="primary", disabled=not sure):
            try:
                path.unlink()
                done(f"Deleted {path.name}")
            except OSError as err:
                st.error(f"Couldn't delete the file: {err}")