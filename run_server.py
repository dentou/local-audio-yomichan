import socketserver
from plugin.consts import HOSTNAME, PORT
from plugin.server import LocalAudioHandler, run_server
from plugin.db_utils import attempt_init_db
from plugin.util import attempt_init_data_dir
import time

# data/local-audio-yomichan
# ├───forvo_files
# │   ├───akitomo
# │   ├───kaoring
# │   ├───poyotan
# │   ├───skent
# │   └───strawberrybrown
# ├───jpod_files
# │   └───media
# ├───nhk16_files
# │   └───audio
# └───shinmeikai8_files
#     └───media

class DebugTCPServer(socketserver.TCPServer):
    # https://stackoverflow.com/a/42147927
    allow_reuse_address = True

if __name__ == "__main__":
    # If we're not in Anki, run the server directly and blocking for easier debugging
    attempt_init_data_dir()
    attempt_init_db()

    # print("Running local audio server in debug mode...")
    # httpd = DebugTCPServer((HOSTNAME, PORT), LocalAudioHandler)
    # httpd.serve_forever()
    thread = run_server()
    print("Server running... Press Ctrl+C to exit.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Server stopped.")

