# watcher.py

from watchdog.events import FileSystemEventHandler
from git_ops import git_has_changes, git_commit_and_push
from tests import run_browser_test
from config import WATCH_EXTENSIONS, COMMIT_PREFIX
import time

class CodeChangeHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if event.is_directory:
            return

        if not event.src_path.endswith(WATCH_EXTENSIONS):
            return

        print(f"📄 Alteração detectada: {event.src_path}")

        time.sleep(1)  # evita múltiplos triggers

        if not git_has_changes():
            return

        print("🧪 Rodando teste no navegador...")
        if not run_browser_test():
            print("🚫 Commit abortado (teste falhou)")
            return

        commit_msg = f"{COMMIT_PREFIX} update code"
        print("🚀 Commitando e enviando...")
        git_commit_and_push(commit_msg)
