# app.py
from h2o_wave import main, app, Q, ui

@app('/construction_dashboard')
async def serve(q: Q):
    # Step 1: Initialize the UI Shell Layout grid once per browser session
    if not q.client.initialized:
        q.page['meta'] = ui.meta_card(box='', title='Builder Operational Intelligence')
        
        # Corporate palette styling configuration
        q.page['header'] = ui.header_card(
            box='1 1 12 1',
            title='Master Construction Rollup',
            subtitle='Real-Time Operational & Commitment Tracking Pivot',
            icon='ConstructionCone',
            nav=[ui.nav_group('Dashboards', items=[ui.nav_item(name='#master', label='Operational Rollup')])]
        )
        q.client.initialized = True

    # Mock Data Seed representing the target architecture schema matching DuckDB output
    mock_rows = [
        ['Northview', 'Frame', 'Dry-In', 'Roofing', 'YELLOW_85', 'COMPLETE', 'HEALTHY'],
        ['NW Parkway', 'Sheetrock', 'Cabinets', 'Cabinets', 'RED_65', 'WAITING', 'WARNING'],
        ['Oak Ridge', 'Paint', 'Flooring', 'Flooring', 'COMPLETE', 'COMPLETE', 'HEALTHY'],
        ['Cedar Creek', 'Foundation', 'Frame', 'Framing', 'COMPLETE', 'COMPLETE', 'HEALTHY']
    ]

    # Convert structural mock metrics into H2O Wave tagged table items natively
    table_rows = []
    for idx, row in enumerate(mock_rows):
        po_tag = "DONE" if row[4] == 'COMPLETE' else ("FAIL" if "RED" in row[4] else "CHECK")
        po_label = "Complete" if row[4] == 'COMPLETE' else row[4].split('_')[1] + "%"
        
        proc_tag = "DONE" if row[5] == 'COMPLETE' else "CHECK"
        proc_label = "Complete" if row[5] == 'COMPLETE' else "Waiting"
        
        health_tag = "DONE" if row[6] == 'HEALTHY' else "FAIL"
        health_label = "🟢" if row[6] == 'HEALTHY' else "🟡"

        table_rows.append(ui.table_row(
            name=f'row_{idx}',
            cells=[row[0], row[1], row[2], row[3], po_tag, proc_tag, health_label]
        ))

    # Step 2: Build and position the responsive Sheet 1 Form Card Grid
    q.page['rollup_table'] = ui.form_card(
        box='1 2 12 9',
        items=[
            ui.table(
                name='master_rollup',
                columns=[
                    ui.table_column(name='address', label='Address', sortable=True, min_width='150px'),
                    ui.table_column(name='phase', label='Current Phase'),
                    ui.table_column(name='milestone', label='Next Critical Milestone'),
                    ui.table_column(name='bottleneck', label='Bottleneck Trade'),
                    ui.table_column(name='po_status', label='PO Status', cell_type=ui.tag_table_cell_type(
                        name='po_tags', tags=[
                            ui.tag(label='Complete', color='$mint'),
                            ui.tag(label='65%', color='$red'),
                            ui.tag(label='85%', color='$amber')
                        ]
                    )),
                    ui.table_column(name='proc_status', label='Procurement Status', cell_type=ui.tag_table_cell_type(
                        name='proc_tags', tags=[
                            ui.tag(label='Complete', color='$mint'),
                            ui.tag(label='Waiting', color='$amber')
                        ]
                    )),
                    ui.table_column(name='schedule_health', label='Schedule Health', align='center')
                ],
                rows=table_rows,
                downloadable=True
            )
        ]
    )

    # Save state transactional changes and render
    await q.page.save()