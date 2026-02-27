notebooks = [
    "Migrating SAS Code to Databricks - FERC-GIT/03 - Macros.py",
    "Migrating SAS Code to Databricks - FERC-GIT/04 - Transpose and Merging Rows.py"
]

for notebook_path in notebooks:
    dbutils.notebook.run(notebook_path, 0)