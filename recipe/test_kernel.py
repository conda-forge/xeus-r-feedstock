"""Start the installed kernel, and run a few cells in it."""

from jupyter_client.manager import start_new_kernel

# Generous: some platforms are emulated.
TIMEOUT = 300

CELLS = [
    ("1 + 1", "execute_result", "text/plain", "[1] 2"),
    # display_data() comes from hera.
    (
        'display_data(list("text/html" = "<b>hi</b>"))',
        "display_data",
        "text/html",
        "<b>hi</b>",
    ),
    ("plot(1:3)", "display_data", "image/png", None),
]


def run(client, code):
    messages = []
    reply = client.execute_interactive(
        code, timeout=TIMEOUT, output_hook=messages.append
    )
    assert reply["content"]["status"] == "ok", (code, reply["content"], messages)
    return messages


manager, client = start_new_kernel(kernel_name="xr", startup_timeout=TIMEOUT)
try:
    for code, msg_type, mime_type, expected in CELLS:
        messages = run(client, code)
        data = [m["content"]["data"] for m in messages if m["msg_type"] == msg_type]
        assert len(data) == 1 and mime_type in data[0], (code, messages)
        assert expected is None or data[0][mime_type] == expected, (code, data)
        print("ok:", code, flush=True)
finally:
    client.stop_channels()
    manager.shutdown_kernel(now=True)
