import nexa as ui


def main():
    commands = [
        ui.Command("Say Hello", icon=ui.Icon.SMILE, group="Demo", shortcut="Ctrl H"),
        ui.Command("Exit", icon=ui.Icon.LOG_OUT, group="Demo"),
    ]
    palette_open = False
    message = "Press Ctrl+K to open the command palette."

    def draw(ctx: ui.UI):
        nonlocal palette_open, message

        # Toggle palette with Ctrl+K
        if ctx.shortcut(ui.Mod.PRIMARY, ui.Key.K):
            palette_open = True

        # Display a status message
        ctx.label(message)

        # Render the command palette
        palette_open, idx = ctx.command_palette(palette_open, commands)

        # Handle the selected command
        if idx == 0:
            message = "Hello from the command palette!"
        elif idx == 1:
            ctx.quit()

    with ui.App("Command Palette Demo", width=600, height=400) as app:
        app.run(draw)


if __name__ == "__main__":
    main()
