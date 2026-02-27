notebooks = [
    "/Workspace/Users/pawanpreet.sangari@databricks.com/RADV/radv-demo/Migrating SAS Code to Databricks - FERC-GIT/04 - Transpose and Merging Rows",
    "/Workspace/Users/pawanpreet.sangari@databricks.com/RADV/radv-demo/Migrating SAS Code to Databricks - FERC-GIT/02 - Date Time Variables",
    "/Workspace/Users/pawanpreet.sangari@databricks.com/RADV/radv-demo/Migrating SAS Code to Databricks - FERC-GIT/03 - Macros"
]

for notebook_path in notebooks:
    dbutils.notebook.run(notebook_path, 0)