from io import BytesIO

from nicegui import ui

from data_workbench.ingestion import load_csv
from data_workbench.profiling import profile_dataset


def launch_ui():
    ui.label('Data Workbench')
    file_label = ui.label('No file selected')

    df = None

    async def handle_upload(event):
        nonlocal df

        content = await event.file.read()
        buffer = BytesIO(content)
        df = load_csv(buffer)

        file_label.set_text(event.file.name)
        
        scan_button.enable()

    ui.upload(on_upload=handle_upload).classes(
        'max-w-full'
    ).props('accept=.csv auto-upload label="Load CSV"')

    def profile_click():
        if df is None:
            return

        profile_dataset_result = profile_dataset(df)
        row_count_label.set_text(
            f"Row count: {profile_dataset_result['row_count']}"
        )
        column_count_label.set_text(
            f"Column count: {profile_dataset_result['column_count']}"
        )
        missing_cells_label.set_text(
            f"Row count: {profile_dataset_result['missing_cells']}"
        )
        duplicate_row_label.set_text(
            f"Row count: {profile_dataset_result['duplicate_rows']}"
        )

    scan_button = ui.button('Scan file', on_click=profile_click).disable()

    row_count_label = ui.label("Row count:")
    column_count_label = ui.label("Column count:")
    missing_cells_label = ui.label("Missing cells:")
    duplicate_row_label = ui.label("Duplicate rows:")

    ui.run(
        native=True,
        title="Data Workbench",
        window_size=(1280, 720),
        fullscreen=False,
        reload=False
    )