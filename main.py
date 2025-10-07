# Last updated: 2025-01-27 17:47:07 CST
# from flask import Flask, render_template, request, Response
# from google.cloud.sql.connector import Connector, IPTypes
# import pg8000
# import sqlalchemy
# import logging
# import json
# import os
# import re
# import requests
# # import asyncio
# from datetime import datetime

# reserved_words = {
#     "a",
#     "abort",
#     "abs",
#     "absolute",
#     "access",
#     "action",
#     "add",
#     "admin",
#     "after",
#     "aggregate",
#     "alias",
#     "all",
#     "allocate",
#     "also",
#     "alter",
#     "always",
#     "analyse",
#     "analyze",
#     "and",
#     "any",
#     "array",
#     "as",
#     "asc",
#     "asensitive",
#     "assertion",
#     "assignment",
#     "asymmetric",
#     "at",
#     "attach",
#     "attribute",
#     "authorization",
#     "avg",
#     "backward",
#     "before",
#     "begin",
#     "between",
#     "bigint",
#     "binary",
#     "bit",
#     "blob",
#     "boolean",
#     "both",
#     "breadth",
#     "by",
#     "c",
#     "cache",
#     "call",
#     "called",
#     "cardinality",
#     "cascade",
#     "cascaded",
#     "case",
#     "cast",
#     "catalog",
#     "chain",
#     "char",
#     "character",
#     "characteristics",
#     "check",
#     "checkpoint",
#     "class",
#     "class_origin",
#     "clob",
#     "close",
#     "cluster",
#     "coalesce",
#     "collate",
#     "collation",
#     "column",
#     "columns",
#     "comment",
#     "commit",
#     "committed",
#     "completion",
#     "concurrently",
#     "condition",
#     "configuration",
#     "conflict",
#     "connect",
#     "connection",
#     "constraint",
#     "constraints",
#     "constructor",
#     "contains",
#     "content",
#     "continue",
#     "conversion",
#     "convert",
#     "copy",
#     "corr",
#     "corresponding",
#     "cost",
#     "count",
#     "covar_pop",
#     "covar_samp",
#     "create",
#     "cross",
#     "csv",
#     "cube",
#     "cume_dist",
#     "current",
#     "current_date",
#     "current_default_transform_group",
#     "current_path",
#     "current_role",
#     "current_schema",
#     "current_time",
#     "current_timestamp",
#     "current_transform_group_for_type",
#     "current_user",
#     "cursor",
#     "cycle",
#     "data",
#     "database",
#     "date",
#     "day",
#     "deallocate",
#     "dec",
#     "decimal",
#     "declare",
#     "default",
#     "defaults",
#     "deferrable",
#     "deferred",
#     "define",
#     "defined",
#     "definer",
#     "delete",
#     "delimiter",
#     "delimiters",
#     "dense_rank",
#     "depth",
#     "deref",
#     "derived",
#     "desc",
#     "describe",
#     "descriptor",
#     "detach",
#     "deterministic",
#     "diagnostics",
#     "disconnect",
#     "distinct",
#     "do",
#     "domain",
#     "double",
#     "drop",
#     "dynamic",
#     "each",
#     "element",
#     "else",
#     "empty",
#     "encoding",
#     "encrypted",
#     "end",
#     "end-exec",
#     "enum",
#     "equals",
#     "error",
#     "escape",
#     "event",
#     "every",
#     "except",
#     "exception",
#     "exclude",
#     "excluding",
#     "exclusive",
#     "exec",
#     "execute",
#     "exists",
#     "exp",
#     "explain",
#     "expression",
#     "extension",
#     "external",
#     "extract",
#     "false",
#     "family",
#     "fetch",
#     "filter",
#     "final",
#     "first",
#     "float",
#     "floor",
#     "following",
#     "for",
#     "force",
#     "foreign",
#     "forward",
#     "found",
#     "frame_row",
#     "free",
#     "from",
#     "full",
#     "function",
#     "fusion",
#     "g",
#     "general",
#     "generated",
#     "get",
#     "global",
#     "go",
#     "goto",
#     "grant",
#     "granted",
#     "greatest",
#     "group",
#     "grouping",
#     "groups",
#     "handler",
#     "having",
#     "header",
#     "hierarchy",
#     "hold",
#     "hour",
#     "identity",
#     "if",
#     "ignore",
#     "ilike",
#     "immediate",
#     "immutable",
#     "implementation",
#     "implicit",
#     "import",
#     "in",
#     "include",
#     "including",
#     "increment",
#     "index",
#     "indexes",
#     "indicator",
#     "inherit",
#     "inherits",
#     "initial",
#     "initially",
#     "inner",
#     "inout",
#     "input",
#     "insensitive",
#     "insert",
#     "instance",
#     "instantiable",
#     "instead",
#     "int",
#     "integer",
#     "intersect",
#     "interval",
#     "into",
#     "invoker",
#     "is",
#     "isnull",
#     "isolation",
#     "join",
#     "k",
#     "key",
#     "key_member",
#     "key_type",
#     "label",
#     "lag",
#     "language",
#     "large",
#     "last",
#     "lateral",
#     "lead",
#     "leading",
#     "least",
#     "left",
#     "length",
#     "level",
#     "like",
#     "limit",
#     "link",
#     "listen",
#     "ln",
#     "load",
#     "local",
#     "localtime",
#     "localtimestamp",
#     "location",
#     "locator",
#     "lock",
#     "locked",
#     "log",
#     "logged",
#     "lower",
#     "m",
#     "map",
#     "mapping",
#     "match",
#     "materialized",
#     "max",
#     "maxvalue",
#     "member",
#     "merge",
#     "message_length",
#     "message_octet_length",
#     "message_text",
#     "method",
#     "min",
#     "minute",
#     "minvalue",
#     "mod",
#     "mode",
#     "modifies",
#     "modify",
#     "module",
#     "month",
#     "more",
#     "move",
#     "multiset",
#     "mumps",
#     "name",
#     "names",
#     "namespace",
#     "national",
#     "natural",
#     "nchar",
#     "nclob",
#     "nesting",
#     "new",
#     "next",
#     "nfc",
#     "nfd",
#     "nfkc",
#     "nfkd",
#     "no",
#     "none",
#     "normalize",
#     "normalized",
#     "not",
#     "nothing",
#     "notice",
#     "notnull",
#     "now",
#     "null",
#     "nullif",
#     "nulls",
#     "number",
#     "numeric",
#     "object",
#     "octet_length",
#     "of",
#     "off",
#     "offset",
#     "old",
#     "on",
#     "only",
#     "open",
#     "operation",
#     "operator",
#     "option",
#     "options",
#     "or",
#     "order",
#     "ordering",
#     "ordinary",
#     "organization",
#     "others",
#     "out",
#     "outer",
#     "output",
#     "over",
#     "overlaps",
#     "overlay",
#     "overriding",
#     "owned",
#     "owner",
#     "p",
#     "pad",
#     "parameter",
#     "parameters",
#     "parser",
#     "partial",
#     "partition",
#     "passing",
#     "password",
#     "path",
#     "percent_rank",
#     "percentile_cont",
#     "percentile_disc",
#     "placing",
#     "plan",
#     "plans",
#     "policy",
#     "portion",
#     "position",
#     "power",
#     "preceding",
#     "precision",
#     "prepare",
#     "prepared",
#     "preserve",
#     "primary",
#     "prior",
#     "privileges",
#     "procedural",
#     "procedure",
#     "process",
#     "program",
#     "property",
#     "protocol",
#     "public",
#     "publication",
#     "quote",
#     "range",
#     "rank",
#     "read",
#     "reads",
#     "real",
#     "reassign",
#     "recheck",
#     "recursive",
#     "ref",
#     "references",
#     "referencing",
#     "regr_avgx",
#     "regr_avgy",
#     "regr_count",
#     "regr_intercept",
#     "regr_r2",
#     "regr_slope",
#     "regr_sxx",
#     "regr_sxy",
#     "regr_syy",
#     "reindex",
#     "relative",
#     "release",
#     "rename",
#     "repeatable",
#     "replace",
#     "replica",
#     "reset",
#     "respect",
#     "restart",
#     "restrict",
#     "result",
#     "return",
#     "returning",
#     "returns",
#     "revoke",
#     "right",
#     "role",
#     "rollback",
#     "rollup",
#     "routine",
#     "row",
#     "rows",
#     "row_number",
#     "rule",
#     "savepoint",
#     "schema",
#     "schemas",
#     "scope",
#     "scroll",
#     "search",
#     "second",
#     "section",
#     "security",
#     "select",
#     "self",
#     "sensitive",
#     "sequence",
#     "sequences",
#     "serializable",
#     "server",
#     "session",
#     "session_user",
#     "set",
#     "setof",
#     "sets",
#     "share",
#     "show",
#     "similar",
#     "simple",
#     "size",
#     "skip",
#     "smallint",
#     "snapshot",
#     "some",
#     "source",
#     "space",
#     "specific",
#     "specifictype",
#     "sql",
#     "sqlcode",
#     "sqlerrm",
#     "sqlstate",
#     "sqrt",
#     "stable",
#     "standalone",
#     "start",
#     "state",
#     "statement",
#     "static",
#     "statistics",
#     "stddev_pop",
#     "stddev_samp",
#     "stdin",
#     "stdout",
#     "storage",
#     "stored",
#     "strict",
#     "strip",
#     "structure",
#     "style",
#     "subclass_origin",
#     "submultiset",
#     "subscription",
#     "substring",
#     "sum",
#     "support",
#     "symmetric",
#     "sysid",
#     "system",
#     "system_user",
#     "t",
#     "table",
#     "tables",
#     "tablesample",
#     "tablespace",
#     "temp",
#     "template",
#     "temporary",
#     "text",
#     "then",
#     "ties",
#     "time",
#     "timestamp",
#     "timezone_hour",
#     "timezone_minute",
#     "to",
#     "token",
#     "top",
#     "trailing",
#     "transaction",
#     "transform",
#     "transforms",
#     "translate",
#     "translation",
#     "treat",
#     "trigger",
#     "trigger_name",
#     "trim",
#     "true",
#     "truncate",
#     "trusted",
#     "type",
#     "types",
#     "uescape",
#     "unbounded",
#     "uncommitted",
#     "under",
#     "unencrypted",
#     "union",
#     "unique",
#     "unknown",
#     "unlisten",
#     "unnamed",
#     "unnest",
#     "until",
#     "update",
#     "upper",
#     "usage",
#     "user",
#     "using",
#     "vacuum",
#     "valid",
#     "validate",
#     "validator",
#     "value",
#     "values",
#     "var_pop",
#     "var_samp",
#     "varchar",
#     "variadic",
#     "varying",
#     "verbose",
#     "version",
#     "view",
#     "views",
#     "volatile",
#     "when",
#     "where",
#     "whitespace",
#     "width_bucket",
#     "window",
#     "with",
#     "within",
#     "without",
#     "work",
#     "wrapper",
#     "write",
#     "xml",
#     "xmlagg",
#     "xmlattributes",
#     "xmlconcat",
#     "xmldocument",
#     "xmlelement",
#     "xmlforest",
#     "xmlnamespaces",
#     "xmlparse",
#     "xmlpi",
#     "xmlroot",
#     "xmlserialize",
#     "xmltable",
#     "year",
#     "yes",
#     "zone"
# }


# app = Flask(__name__)

# # main function
# # async def record_update(request)  -> Response:
# @app.route('/recordupdate', methods=['GET', 'POST'])
# def record_update() -> Response:


#     instance_connection_name = os.environ.get("INSTANCE_CONNECTION_NAME") # e.g. 'project:region:instance'
#     db_user = os.environ.get("DB_USER")  # e.g. 'my-db-user'
#     db_pass = os.environ.get("DB_PASS")  # e.g. 'my-db-password'
#     db_name = os.environ.get("DB_NAME")  # e.g. 'my-database'
#     if instance_connection_name:
#         return instance_connection_name
#     else:
#         return "nope"

#     # # Get JSON body from request
#     # try:
#     #     req_body = request.get_json()
#     #     logging.info("Request body recieved: {req_body}")
#     # except ValueError:
#     #     return record_update_response("request body must be valid JSON", False, 400)

#     # # Make sure body method is POST
#     # if request.method != "POST":
#     #     return record_update_response("request method must be POST", False, 405)
    
#     # # Make sure body contains the values we need
#     # if "app_type" not in req_body or "app_version" not in req_body or "record_action" not in req_body or "record_id" not in req_body:
#     #     return record_update_response("request body must contain app_type, app_version, record_action, and record_id", False, 400)
    
#     # if req_body["record_id"] == "":
#     #     return record_update_response("record_id must not be empty", False, 400)

#     # # init_db lazily instantiates a database connection pool. Users of Cloud Run or
#     # # App Engine may wish to skip this lazy instantiation and connect as soon
#     # # as the function is loaded. This is primarily to help testing.
#     # """Initiates connection to database and its structure."""

#     # # connect to database
#     # try:
#     #     pool = connect_with_connector()
#     #     return pool
#     # except Exception as e:
#     #     return Response(
#     #         response=f"Unable to create database connection pool. Error: {e}",
#     #         status=500,
#     #     )
        

#     # # Duplicate the work to the test version # TODO: ADD BACK IN ONCE FIGURE OUT THE GENERAL WORKFLOW
#     # if req_body["app_version"].lower() != "live" and req_body["app_version"].lower() != "test":
#     #     other_req_body = req_body.copy()
#     #     other_req_body["app_version"] = "test"
#     #     asyncio.create_task(record_update_work(db, other_req_body))
    
#     # return record_update_work(pool, req_body)

# def record_update_work(pool: sqlalchemy.pool.Pool, req_body) -> Response:

    
#     # Convert app_version to a valid database identifier
#     app_version = convert_to_db_identifier(req_body["app_version"])

#     # Create Schema based on app_version
#     if app_version == "live":
#         schema_name = "bubble_live"
#         with pool.connect as conn:
#             conn.execute(sqlalchemy.text(("CREATE SCHEMA IF NOT EXISTS bubble_live")))
#             conn.commit()
#             return "yes"
#     else:
#         schema_name = f"bubble_cvtest_{app_version}" ##TODO: CHANGE TO "bubble_dev_" WHEN READY TO REPLACE HISTORICAL DATA
#         with pool.connect as conn:
#             conn.execute(sqlalchemy.text((f"CREATE SCHEMA IF NOT EXISTS {schema_name}")))
#             conn.commit()

#     # # Convert app_type to valid database identifier
#     # table_name = convert_to_db_identifier(req_body["app_type"])

#     # # Check if table exists
#     # tables = conn.execute(sqlalchemy.text((f"""
                   
#     #     SELECT table_name
#     #     FROM information_schema.tables
#     #     WHERE table_schema = '{schema_name}'
#     #     AND table_name LIKE '{table_name}'
                   
#     # """))).fetchall()
#     # if len(tables) == 0:
#     #     return record_update_response(f"table {schema_name}.{table_name} does not exist.", True, 200)

#     # # Delete record if record_action is DELETE
#     # if req_body["record_action"].lower() == "delete":
#     #     # Delete record
#     #     conn.execute(sqlalchemy.text((f"DELETE FROM {schema_name}.{table_name} WHERE id = '{req_body['record_id']}'")))
#     #     conn.commit()
#     #     return record_update_response("record deleted", False, 200)
    
#     # # Get record from bubble
#     # bubble_api_url = build_bubble_data_api_url(req_body["app_version"], req_body["app_type"], req_body["record_id"])
#     # bubble_response = requests.get(bubble_api_url, headers={"Authorization": f"Bearer {os.environ.get('BUBBLE_API_KEY')}"}, timeout=10)
#     # if bubble_response.status_code != 200:
#     #     return record_update_response(f"failed to get record from bubble at {bubble_api_url}. Bubble message: {bubble_response.text}", False, bubble_response.status_code)
    
#     # # Check if record exists in database
#     # db_record = conn.execute(sqlalchemy.text((f"SELECT modified_date FROM {schema_name}.{table_name} WHERE id = '{req_body['record_id']}'"))).fetchone()

#     # # Get JSON
#     # # Note: Bubble records will be in sentence case for the most part (ex: "Modified Date" in Bubble = "modified_date" in database)
#     # record = bubble_response.json()["response"]

#     # bubble_older = False

#     # # Check if record exists in database
#     # if db_record is not None:
#     #     # Check if record is older than database record
#     #     bubble_older = datetime.fromisoformat(record["Modified Date"]).replace(tzinfo=None) < db_record[0]
#     #     if bubble_older:
#     #         return record_update_response("database record is newer. No action taken.", False, 200)

#     # # Convert record to DB friendly format
#     # converted_record = {}
#     # for key, value in record.items():
#     #     if key == "_id": # bubble formats the id this way, but database doesn't use leading underscore
#     #         converted_record["id"] = value
#     #     else:
#     #         converted_record[convert_to_db_identifier(key)] = value

#     # # Make sure columns match
#     # columns = conn.execute(sqlalchemy.text((f"""
                   
#     #     SELECT
#     #         column_name,
#     #         data_type,
#     #         is_nullable,
#     #         column_default,
#     #         character_maximum_length
#     #     FROM
#     #         information_schema.columns
#     #     WHERE
#     #         table_name = '{table_name}'
#     #         and table_schema = '{schema_name}'
                   
#     # """))).fetchall()
#     # column_names = [column[0] for column in columns]
#     # data_types = [column[1] for column in columns]
#     # for key, value in converted_record.items():
#     #     if key not in column_names:
#     #         return record_update_response(f"column {key} does not exist for {schema_name}.{table_name}.", True, 200)
#     #     else:
#     #         index = column_names.index(key)
#     #         # data_type_json = json.loads(data_types[index])
#     #         # data_type = data_type_json["type"]

#     #         data_type = data_types[index]
#     #         # Convert database descriptions of data types to real data types that can be used when creating tables
#     #         if data_type == "character varying":
#     #             data_type = "string"
#     #         if data_type == "double precision":
#     #             data_type = "float64"
#     #         if data_type == "timestamp without time zone":
#     #             data_type = "timestamp"
#     #         # Check if key is a datetime
#     #         if isinstance(value, str):
#     #             try:
#     #                 key_as_date = datetime.fromisoformat(converted_record[key])
#     #                 converted_record[key] = key_as_date
#     #             except ValueError:
#     #                 pass
#     #         if get_db_datatype(converted_record[key]) != data_type:
#     #             return record_update_response(f"column {key} has incorrect datatype", True, 200)
    
#     # match req_body["record_action"].lower():
#     #     case "insert":
#     #         if db_record is not None:
#     #             # Delete record from database, we know for sure at this point that the bubble record is newer
#     #             conn.execute(sqlalchemy.text((f"DELETE FROM {schema_name}.{table_name} WHERE id = '{req_body['record_id']}'")))
#     #             conn.commit()

#     #         # Create empty variables
#     #         columns_text = "inserted_timestamp, updated_timestamp, "
#     #         values_text = "cast(now() as timestamp), cast(now() as timestamp), "
#     #         values_list = []

#     #         # update variables with converted_record items
#     #         for key, value in converted_record.items():
#     #             if key == "_id":
#     #                 columns_text += "id, "
#     #                 values_text += "%s, "
                    
#     #             else:
#     #                 columns_text += f"{key}, "
                    
#     #                 # #NEW VERSION
#     #                 # if value is not None:
#     #                 #     value = str(value)
#     #                 #     clean_value = remove_special_chars(value)
#     #                 #     values_text += f"'{clean_value}', "

#     #                 # if string or timestamp, wrap in single quotes (replacing any single quotes in value with empty string)
#     #                 if get_db_datatype(value) == "string" or get_db_datatype(value) == "timestamp":
#     #                     clean_value = str(value).replace("'","")
#     #                     values_text += f"'{clean_value}', "
#     #                 # otherwise take value as is
#     #                 else:          
#     #                     values_text += f"{value}, "

#     #         # Insert record
#     #         columns_text = columns_text[:-2]
#     #         values_text = values_text[:-2]

#     #         conn.execute(sqlalchemy.text((f"INSERT INTO {schema_name}.{table_name} ({columns_text}) VALUES ({values_text})")))
#     #         conn.commit()
#     #         return record_update_response("record inserted", False, 200)
#     #     case "update":
#     #         # Create empty variables
#     #         column_and_values_text = "updated_timestamp = cast(now() as timestamp), "
#     #         values_list = []

#     #         # update variables with converted_record items
#     #         for key, value in converted_record.items():

#     #             # save id value separately
#     #             if key.lower() == "id":
#     #                 id_value = str(value)
#     #             # if string or timestamp, wrap in single quotes (replacing single quotes in value with empty string)
#     #             if get_db_datatype(value) == "string" or get_db_datatype(value) == "timestamp":
#     #                 clean_value = str(value).replace("'","")
#     #                 column_and_values_text += f"{key} = '{clean_value}', "
#     #             # otherwise take value as is
#     #             else:          
#     #                 column_and_values_text += f"{key} = {value}, "

#     #         # Update record
#     #         values_list.append(req_body["record_id"])
#     #         column_and_values_text = column_and_values_text[:-2]

#     #         conn.execute(sqlalchemy.text(f"UPDATE {schema_name}.{table_name} SET {column_and_values_text} WHERE id = '{id_value}'"))
#     #         conn.commit()
#     #         return record_update_response("record updated", False, 200)
#     #     case _:
#     #         return record_update_response("record_action must be INSERT or UPDATE or DELETE", False, 400)



# ############## HELPER FUNCTIONS ##############

# def chunk_list(list, n):
#     for i in range(0, len(list), n):
#         yield list[i:i + n]

# def convert_to_db_identifier(to_convert: str) -> str:
#     identifier = re.sub("[^0-9a-zA-Z_]+", "_", to_convert).lower()
#     # if identifier.lower() in reserved_words: ##TODO: RE-EVALUATE. CURRENTLY CREATING ISSUE BECAUSE "user" BECOMES "_user"
#     #     return f"_{identifier}"
#     return identifier

# # def remove_special_chars(to_convert: str) -> str:
# #     clean_val = re.sub('[^a-zA-Z0-9 \n\.]', '', to_convert)
# #     return clean_val

# def build_bubble_data_api_url(app_version: str, app_type: str, record_id: str) -> str:
        
#     # "Main" bubble branch example: https://portal.inboldprint.co/version-test/api/1.1/obj/company/123
#     # "Live" bubble branch example: https://portal.inboldprint.co/api/1.1/obj/company/123
    
#     bubble_base_url = os.environ.get("BUBBLE_BASE_URL")
#     if bubble_base_url is None:
#         logging.error("BUBBLE_BASE_URL environment variable is not set")
#         return ""

#     if app_version.lower() == "live":
#         return f"{bubble_base_url}/api/1.1/obj/{app_type}/{record_id}"
#     else:
#         return f"{bubble_base_url}/version-{app_version}/api/1.1/obj/{app_type}/{record_id}"

# def record_update_response(message: str, needs_full_sync: bool, status_code: int = 200) -> Response:
#     return Response(
#         json.dumps(
#             {
#                 "message": message,
#                 "needs_full_sync": needs_full_sync,
#                 "status_code": status_code ##TODO: FIGURE OUT WHY NOT SHOWING UP IN RESPONSE, THEN REMOVE FROM MESSAGE
#             }
#         ),
#         mimetype="application/json",
#         status=status_code
#     )

# def get_db_datatype(value):
#     if isinstance(value, str):
#         return "string"
#     if isinstance(value, bool):
#         return "boolean"
#     if isinstance(value, int):
#         return "int64"
#     if isinstance(value, float):
#         return "float64"
#     # check if datetime
#     if isinstance(value, datetime):
#         return "timestamp"
#     return "string"


# # connect to postgres db in gcp
# def connect_with_connector() -> sqlalchemy.pool.Pool:
#     """
#     Initializes a connection pool for a Cloud SQL instance of Postgres.

#     Uses the Cloud SQL Python Connector package.
#     """
#     # Note: Saving credentials in environment variables is convenient, but not
#     # secure - consider a more secure solution such as
#     # Cloud Secret Manager (https://cloud.google.com/secret-manager) to help
#     # keep secrets safe.

#     instance_connection_name = os.environ.get("INSTANCE_CONNECTION_NAME") # e.g. 'project:region:instance'
#     db_user = os.environ.get("DB_USER")  # e.g. 'my-db-user'
#     db_pass = os.environ.get("DB_PASS")  # e.g. 'my-db-password'
#     db_name = os.environ.get("DB_NAME")  # e.g. 'my-database'
    
#     # make sure environment variables are populated
#     if instance_connection_name is None or db_user is None or db_pass is None or db_name is None:
#         return Response(
#             response=f"Missing database connection environment variables. Make sure each of these is populated: INSTANCE_CONNECTION_NAME, DB_USER, DB_PASS, & DB_NAME",
#             status=400,
#         )


#     ip_type = IPTypes.PRIVATE if os.environ.get("PRIVATE_IP") is True else IPTypes.PUBLIC

#     # initialize Cloud SQL Python Connector object
#     connector = Connector()

#     # get connection engine
#     def getconn() -> pg8000.dbapi.Connection:
#         engine: pg8000.dbapi.Connection = connector.connect(
#             instance_connection_name,
#             "pg8000",
#             user=db_user,
#             password=db_pass,
#             db=db_name,
#             ip_type=ip_type,
#         )
#         return engine

#     # The Cloud SQL Python Connector can be used with SQLAlchemy
#     # using the 'creator' argument to 'create_engine'
#     pool = sqlalchemy.create_engine(
#         "postgresql+pg8000://",
#         creator=getconn#,
#         # # [START_EXCLUDE]
#         # # Pool size is the maximum number of permanent connections to keep.
#         # pool_size=5,
#         # # Temporarily exceeds the set pool_size if no connections are available.
#         # max_overflow=2,
#         # # The total number of concurrent connections for your application will be
#         # # a total of pool_size and max_overflow.
#         # # 'pool_timeout' is the maximum number of seconds to wait when retrieving a
#         # # new connection from the pool. After the specified amount of time, an
#         # # exception will be thrown.
#         # pool_timeout=30,  # 30 seconds
#         # # 'pool_recycle' is the maximum number of seconds a connection can persist.
#         # # Connections that live longer than the specified amount of time will be
#         # # re-established
#         # pool_recycle=1800,  # 30 minutes
#         # # [END_EXCLUDE]
#     )
    
#     return pool




# if __name__ == "__main__":

#      ## NOTE: need to run below commands cli to run this locally (happens automatically in cloud run)
#      # 1) gcloud auth login
#      # 2) gcloud config set project prod-ibp-platform

#     app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
    
#     # add local environment variable handling
#     from dotenv import load_dotenv
#     from pathlib import Path 
#     dotenv_path = Path('variables.env')
#     load_dotenv(dotenv_path=dotenv_path)


from flask import Flask, render_template, request, Response
from google.cloud.sql.connector import Connector, IPTypes
import pg8000
import sqlalchemy
import logging
import json
import os
import re
import requests
import asyncio
from datetime import datetime

reserved_words = {
    "a",
    "abort",
    "abs",
    "absolute",
    "access",
    "action",
    "add",
    "admin",
    "after",
    "aggregate",
    "alias",
    "all",
    "allocate",
    "also",
    "alter",
    "always",
    "analyse",
    "analyze",
    "and",
    "any",
    "array",
    "as",
    "asc",
    "asensitive",
    "assertion",
    "assignment",
    "asymmetric",
    "at",
    "attach",
    "attribute",
    "authorization",
    "avg",
    "backward",
    "before",
    "begin",
    "between",
    "bigint",
    "binary",
    "bit",
    "blob",
    "boolean",
    "both",
    "breadth",
    "by",
    "c",
    "cache",
    "call",
    "called",
    "cardinality",
    "cascade",
    "cascaded",
    "case",
    "cast",
    "catalog",
    "chain",
    "char",
    "character",
    "characteristics",
    "check",
    "checkpoint",
    "class",
    "class_origin",
    "clob",
    "close",
    "cluster",
    "coalesce",
    "collate",
    "collation",
    "column",
    "columns",
    "comment",
    "commit",
    "committed",
    "completion",
    "concurrently",
    "condition",
    "configuration",
    "conflict",
    "connect",
    "connection",
    "constraint",
    "constraints",
    "constructor",
    "contains",
    "content",
    "continue",
    "conversion",
    "convert",
    "copy",
    "corr",
    "corresponding",
    "cost",
    "count",
    "covar_pop",
    "covar_samp",
    "create",
    "cross",
    "csv",
    "cube",
    "cume_dist",
    "current",
    "current_date",
    "current_default_transform_group",
    "current_path",
    "current_role",
    "current_schema",
    "current_time",
    "current_timestamp",
    "current_transform_group_for_type",
    "current_user",
    "cursor",
    "cycle",
    "data",
    "database",
    "date",
    "day",
    "deallocate",
    "dec",
    "decimal",
    "declare",
    "default",
    "defaults",
    "deferrable",
    "deferred",
    "define",
    "defined",
    "definer",
    "delete",
    "delimiter",
    "delimiters",
    "dense_rank",
    "depth",
    "deref",
    "derived",
    "desc",
    "describe",
    "descriptor",
    "detach",
    "deterministic",
    "diagnostics",
    "disconnect",
    "distinct",
    "do",
    "domain",
    "double",
    "drop",
    "dynamic",
    "each",
    "element",
    "else",
    "empty",
    "encoding",
    "encrypted",
    "end",
    "end-exec",
    "enum",
    "equals",
    "error",
    "escape",
    "event",
    "every",
    "except",
    "exception",
    "exclude",
    "excluding",
    "exclusive",
    "exec",
    "execute",
    "exists",
    "exp",
    "explain",
    "expression",
    "extension",
    "external",
    "extract",
    "false",
    "family",
    "fetch",
    "filter",
    "final",
    "first",
    "float",
    "floor",
    "following",
    "for",
    "force",
    "foreign",
    "forward",
    "found",
    "frame_row",
    "free",
    "from",
    "full",
    "function",
    "fusion",
    "g",
    "general",
    "generated",
    "get",
    "global",
    "go",
    "goto",
    "grant",
    "granted",
    "greatest",
    "group",
    "grouping",
    "groups",
    "handler",
    "having",
    "header",
    "hierarchy",
    "hold",
    "hour",
    "identity",
    "if",
    "ignore",
    "ilike",
    "immediate",
    "immutable",
    "implementation",
    "implicit",
    "import",
    "in",
    "include",
    "including",
    "increment",
    "index",
    "indexes",
    "indicator",
    "inherit",
    "inherits",
    "initial",
    "initially",
    "inner",
    "inout",
    "input",
    "insensitive",
    "insert",
    "instance",
    "instantiable",
    "instead",
    "int",
    "integer",
    "intersect",
    "interval",
    "into",
    "invoker",
    "is",
    "isnull",
    "isolation",
    "join",
    "k",
    "key",
    "key_member",
    "key_type",
    "label",
    "lag",
    "language",
    "large",
    "last",
    "lateral",
    "lead",
    "leading",
    "least",
    "left",
    "length",
    "level",
    "like",
    "limit",
    "link",
    "listen",
    "ln",
    "load",
    "local",
    "localtime",
    "localtimestamp",
    "location",
    "locator",
    "lock",
    "locked",
    "log",
    "logged",
    "lower",
    "m",
    "map",
    "mapping",
    "match",
    "materialized",
    "max",
    "maxvalue",
    "member",
    "merge",
    "message_length",
    "message_octet_length",
    "message_text",
    "method",
    "min",
    "minute",
    "minvalue",
    "mod",
    "mode",
    "modifies",
    "modify",
    "module",
    "month",
    "more",
    "move",
    "multiset",
    "mumps",
    "name",
    "names",
    "namespace",
    "national",
    "natural",
    "nchar",
    "nclob",
    "nesting",
    "new",
    "next",
    "nfc",
    "nfd",
    "nfkc",
    "nfkd",
    "no",
    "none",
    "normalize",
    "normalized",
    "not",
    "nothing",
    "notice",
    "notnull",
    "now",
    "null",
    "nullif",
    "nulls",
    "number",
    "numeric",
    "object",
    "octet_length",
    "of",
    "off",
    "offset",
    "old",
    "on",
    "only",
    "open",
    "operation",
    "operator",
    "option",
    "options",
    "or",
    "order",
    "ordering",
    "ordinary",
    "organization",
    "others",
    "out",
    "outer",
    "output",
    "over",
    "overlaps",
    "overlay",
    "overriding",
    "owned",
    "owner",
    "p",
    "pad",
    "parameter",
    "parameters",
    "parser",
    "partial",
    "partition",
    "passing",
    "password",
    "path",
    "percent_rank",
    "percentile_cont",
    "percentile_disc",
    "placing",
    "plan",
    "plans",
    "policy",
    "portion",
    "position",
    "power",
    "preceding",
    "precision",
    "prepare",
    "prepared",
    "preserve",
    "primary",
    "prior",
    "privileges",
    "procedural",
    "procedure",
    "process",
    "program",
    "property",
    "protocol",
    "public",
    "publication",
    "quote",
    "range",
    "rank",
    "read",
    "reads",
    "real",
    "reassign",
    "recheck",
    "recursive",
    "ref",
    "references",
    "referencing",
    "regr_avgx",
    "regr_avgy",
    "regr_count",
    "regr_intercept",
    "regr_r2",
    "regr_slope",
    "regr_sxx",
    "regr_sxy",
    "regr_syy",
    "reindex",
    "relative",
    "release",
    "rename",
    "repeatable",
    "replace",
    "replica",
    "reset",
    "respect",
    "restart",
    "restrict",
    "result",
    "return",
    "returning",
    "returns",
    "revoke",
    "right",
    "role",
    "rollback",
    "rollup",
    "routine",
    "row",
    "rows",
    "row_number",
    "rule",
    "savepoint",
    "schema",
    "schemas",
    "scope",
    "scroll",
    "search",
    "second",
    "section",
    "security",
    "select",
    "self",
    "sensitive",
    "sequence",
    "sequences",
    "serializable",
    "server",
    "session",
    "session_user",
    "set",
    "setof",
    "sets",
    "share",
    "show",
    "similar",
    "simple",
    "size",
    "skip",
    "smallint",
    "snapshot",
    "some",
    "source",
    "space",
    "specific",
    "specifictype",
    "sql",
    "sqlcode",
    "sqlerrm",
    "sqlstate",
    "sqrt",
    "stable",
    "standalone",
    "start",
    "state",
    "statement",
    "static",
    "statistics",
    "stddev_pop",
    "stddev_samp",
    "stdin",
    "stdout",
    "storage",
    "stored",
    "strict",
    "strip",
    "structure",
    "style",
    "subclass_origin",
    "submultiset",
    "subscription",
    "substring",
    "sum",
    "support",
    "symmetric",
    "sysid",
    "system",
    "system_user",
    "t",
    "table",
    "tables",
    "tablesample",
    "tablespace",
    "temp",
    "template",
    "temporary",
    "text",
    "then",
    "ties",
    "time",
    "timestamp",
    "timezone_hour",
    "timezone_minute",
    "to",
    "token",
    "top",
    "trailing",
    "transaction",
    "transform",
    "transforms",
    "translate",
    "translation",
    "treat",
    "trigger",
    "trigger_name",
    "trim",
    "true",
    "truncate",
    "trusted",
    "type",
    "types",
    "uescape",
    "unbounded",
    "uncommitted",
    "under",
    "unencrypted",
    "union",
    "unique",
    "unknown",
    "unlisten",
    "unnamed",
    "unnest",
    "until",
    "update",
    "upper",
    "usage",
    "user",
    "using",
    "vacuum",
    "valid",
    "validate",
    "validator",
    "value",
    "values",
    "var_pop",
    "var_samp",
    "varchar",
    "variadic",
    "varying",
    "verbose",
    "version",
    "view",
    "views",
    "volatile",
    "when",
    "where",
    "whitespace",
    "width_bucket",
    "window",
    "with",
    "within",
    "without",
    "work",
    "wrapper",
    "write",
    "xml",
    "xmlagg",
    "xmlattributes",
    "xmlconcat",
    "xmldocument",
    "xmlelement",
    "xmlforest",
    "xmlnamespaces",
    "xmlparse",
    "xmlpi",
    "xmlroot",
    "xmlserialize",
    "xmltable",
    "year",
    "yes",
    "zone"
}

# main function
# async def record_update(request)  -> Response:
def record_update(request)  -> Response:

    # Get JSON body from request
    try:
        req_body = request.get_json()
        logging.info("Request body recieved: {req_body}")
    except ValueError:
        return record_update_response("request body must be valid JSON", False, 400)

    # Make sure body method is POST
    if request.method != "POST":
        return record_update_response("request method must be POST", False, 405)
    
    # Make sure body contains the values we need
    if "app_type" not in req_body or "app_version" not in req_body or "record_action" not in req_body or "record_id" not in req_body:
        return record_update_response("request body must contain app_type, app_version, record_action, and record_id", False, 400)
    
    if req_body["record_id"] == "":
        return record_update_response("record_id must not be empty", False, 400)

    # init_db lazily instantiates a database connection pool. Users of Cloud Run or
    # App Engine may wish to skip this lazy instantiation and connect as soon
    # as the function is loaded. This is primarily to help testing.
    """Initiates connection to database and its structure."""

    # connect to database
    try:
        db_pool = connect_with_connector()
        logging.info("Connect to database successfully.")
    except Exception as e:
        return Response(
            response=f"Unable to connect to database. Error: {e}",
            status=500,
        )

    # # Duplicate the work to the test version # TODO: ADD BACK IN ONCE FIGURE OUT THE GENERAL WORKFLOW
    # if req_body["app_version"].lower() != "live" and req_body["app_version"].lower() != "test":
    #     other_req_body = req_body.copy()
    #     other_req_body["app_version"] = "test"
    #     asyncio.create_task(record_update_work(db, other_req_body))
    
    return record_update_work(db_pool, req_body)

def record_update_work(db_pool: sqlalchemy.engine.base.Engine, req_body) -> Response:

    conn = db_pool.connect()

    # Convert app_version to a valid database identifier
    app_version = convert_to_db_identifier(req_body["app_version"])

    # Create Schema based on app_version
    if app_version == "live":
        schema_name = "bubble_live"
        conn.execute(sqlalchemy.text(("CREATE SCHEMA IF NOT EXISTS bubble_live")))
        conn.commit()
    else:
        schema_name = f"bubble_cvtest_{app_version}" ##TODO: CHANGE TO "bubble_dev_" WHEN READY TO REPLACE HISTORICAL DATA
        conn.execute(sqlalchemy.text((f"CREATE SCHEMA IF NOT EXISTS {schema_name}")))
        conn.commit()

    # Convert app_type to valid database identifier
    table_name = convert_to_db_identifier(req_body["app_type"])

    # Check if table exists
    tables = conn.execute(sqlalchemy.text((f"""
                   
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = '{schema_name}'
        AND table_name LIKE '{table_name}'
                   
    """))).fetchall()
    if len(tables) == 0:
        return record_update_response(f"table {schema_name}.{table_name} does not exist.", True, 200)

    # Delete record if record_action is DELETE
    if req_body["record_action"].lower() == "delete":
        # Delete record
        conn.execute(sqlalchemy.text((f"DELETE FROM {schema_name}.{table_name} WHERE id = '{req_body['record_id']}'")))
        conn.commit()
        return record_update_response("record deleted", False, 200)
    
    # Get record from bubble
    bubble_api_url = build_bubble_data_api_url(req_body["app_version"], req_body["app_type"], req_body["record_id"])
    bubble_response = requests.get(bubble_api_url, headers={"Authorization": f"Bearer {os.environ.get('BUBBLE_API_KEY')}"}, timeout=10)
    if bubble_response.status_code != 200:
        return record_update_response(f"failed to get record from bubble at {bubble_api_url}. Bubble message: {bubble_response.text}", False, bubble_response.status_code)
    
    # Check if record exists in database
    db_record = conn.execute(sqlalchemy.text((f"SELECT modified_date FROM {schema_name}.{table_name} WHERE id = '{req_body['record_id']}'"))).fetchone()

    # Get JSON
    # Note: Bubble records will be in sentence case for the most part (ex: "Modified Date" in Bubble = "modified_date" in database)
    record = bubble_response.json()["response"]

    bubble_older = False

    # Check if record exists in database
    if db_record is not None:
        # Check if record is older than database record
        bubble_older = datetime.fromisoformat(record["Modified Date"]).replace(tzinfo=None) < db_record[0]
        if bubble_older:
            return record_update_response("database record is newer. No action taken.", False, 200)

    # Convert record to DB friendly format
    converted_record = {}
    for key, value in record.items():
        if key == "_id": # bubble formats the id this way, but database doesn't use leading underscore
            converted_record["id"] = value
        else:
            converted_record[convert_to_db_identifier(key)] = value

    # Make sure columns match
    columns = conn.execute(sqlalchemy.text((f"""
                   
        SELECT
            column_name,
            data_type,
            is_nullable,
            column_default,
            character_maximum_length
        FROM
            information_schema.columns
        WHERE
            table_name = '{table_name}'
            and table_schema = '{schema_name}'
                   
    """))).fetchall()
    column_names = [column[0] for column in columns]
    data_types = [column[1] for column in columns]
    for key, value in converted_record.items():
        if key not in column_names:
            return record_update_response(f"column {key} does not exist for {schema_name}.{table_name}.", True, 200)
        else:
            index = column_names.index(key)
            # data_type_json = json.loads(data_types[index])
            # data_type = data_type_json["type"]

            data_type = data_types[index]
            # Convert database descriptions of data types to real data types that can be used when creating tables
            if data_type == "character varying":
                data_type = "string"
            if data_type == "double precision":
                data_type = "float64"
            if data_type == "timestamp without time zone":
                data_type = "timestamp"
            # Check if key is a datetime
            if isinstance(value, str):
                try:
                    key_as_date = datetime.fromisoformat(converted_record[key])
                    converted_record[key] = key_as_date
                except ValueError:
                    pass
            if get_db_datatype(converted_record[key]) != data_type:
                return record_update_response(f"column {key} has incorrect datatype", True, 200)
    
    match req_body["record_action"].lower():
        case "insert":
            if db_record is not None:
                # Delete record from database, we know for sure at this point that the bubble record is newer
                conn.execute(sqlalchemy.text((f"DELETE FROM {schema_name}.{table_name} WHERE id = '{req_body['record_id']}'")))
                conn.commit()

            # Create empty variables
            columns_text = "inserted_timestamp, updated_timestamp, "
            values_text = "cast(now() as timestamp), cast(now() as timestamp), "
            values_list = []

            # update variables with converted_record items
            for key, value in converted_record.items():
                if key == "_id":
                    columns_text += "id, "
                    values_text += "%s, "
                    
                else:
                    columns_text += f"{key}, "
                    
                    # #NEW VERSION
                    # if value is not None:
                    #     value = str(value)
                    #     clean_value = remove_special_chars(value)
                    #     values_text += f"'{clean_value}', "

                    # if string or timestamp, wrap in single quotes (replacing any single quotes in value with empty string)
                    if get_db_datatype(value) == "string" or get_db_datatype(value) == "timestamp":
                        clean_value = str(value).replace("'","")
                        values_text += f"'{clean_value}', "
                    # otherwise take value as is
                    else:          
                        values_text += f"{value}, "

            # Insert record
            columns_text = columns_text[:-2]
            values_text = values_text[:-2]

            conn.execute(sqlalchemy.text((f"INSERT INTO {schema_name}.{table_name} ({columns_text}) VALUES ({values_text})")))
            conn.commit()
            return record_update_response("record inserted", False, 200)
        case "update":
            # Create empty variables
            column_and_values_text = "updated_timestamp = cast(now() as timestamp), "
            values_list = []

            # update variables with converted_record items
            for key, value in converted_record.items():

                # save id value separately
                if key.lower() == "id":
                    id_value = str(value)
                # if string or timestamp, wrap in single quotes (replacing single quotes in value with empty string)
                if get_db_datatype(value) == "string" or get_db_datatype(value) == "timestamp":
                    clean_value = str(value).replace("'","")
                    column_and_values_text += f"{key} = '{clean_value}', "
                # otherwise take value as is
                else:          
                    column_and_values_text += f"{key} = {value}, "

            # Update record
            values_list.append(req_body["record_id"])
            column_and_values_text = column_and_values_text[:-2]

            conn.execute(sqlalchemy.text(f"UPDATE {schema_name}.{table_name} SET {column_and_values_text} WHERE id = '{id_value}'"))
            conn.commit()
            return record_update_response("record updated", False, 200)
        case _:
            return record_update_response("record_action must be INSERT or UPDATE or DELETE", False, 400)



############## HELPER FUNCTIONS ##############

def chunk_list(list, n):
    for i in range(0, len(list), n):
        yield list[i:i + n]

def convert_to_db_identifier(to_convert: str) -> str:
    identifier = re.sub("[^0-9a-zA-Z_]+", "_", to_convert).lower()
    # if identifier.lower() in reserved_words: ##TODO: RE-EVALUATE. CURRENTLY CREATING ISSUE BECAUSE "user" BECOMES "_user"
    #     return f"_{identifier}"
    return identifier

# def remove_special_chars(to_convert: str) -> str:
#     clean_val = re.sub('[^a-zA-Z0-9 \n\.]', '', to_convert)
#     return clean_val

def build_bubble_data_api_url(app_version: str, app_type: str, record_id: str) -> str:
        
    # "Main" bubble branch example: https://portal.inboldprint.co/version-test/api/1.1/obj/company/123
    # "Live" bubble branch example: https://portal.inboldprint.co/api/1.1/obj/company/123
    
    bubble_base_url = os.environ.get("BUBBLE_BASE_URL")
    if bubble_base_url is None:
        logging.error("BUBBLE_BASE_URL environment variable is not set")
        return ""

    if app_version.lower() == "live":
        return f"{bubble_base_url}/api/1.1/obj/{app_type}/{record_id}"
    else:
        return f"{bubble_base_url}/version-{app_version}/api/1.1/obj/{app_type}/{record_id}"

def record_update_response(message: str, needs_full_sync: bool, status_code: int = 200) -> Response:
    return Response(
        json.dumps(
            {
                "message": message,
                "needs_full_sync": needs_full_sync,
                "status_code": status_code ##TODO: FIGURE OUT WHY NOT SHOWING UP IN RESPONSE, THEN REMOVE FROM MESSAGE
            }
        ),
        mimetype="application/json",
        status=status_code
    )

def get_db_datatype(value):
    if isinstance(value, str):
        return "string"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "int64"
    if isinstance(value, float):
        return "float64"
    # check if datetime
    if isinstance(value, datetime):
        return "timestamp"
    return "string"


# connect to postgres db in gcp
def connect_with_connector() -> sqlalchemy.engine.base.Engine:
    """
    Initializes a connection pool for a Cloud SQL instance of Postgres.

    Uses the Cloud SQL Python Connector package.
    """
    # Note: Saving credentials in environment variables is convenient, but not
    # secure - consider a more secure solution such as
    # Cloud Secret Manager (https://cloud.google.com/secret-manager) to help
    # keep secrets safe.

    instance_connection_name = os.environ.get("INSTANCE_CONNECTION_NAME") # e.g. 'project:region:instance'
    db_user = os.environ["DB_USER"]  # e.g. 'my-db-user'
    db_pass = os.environ["DB_PASS"]  # e.g. 'my-db-password'
    db_name = os.environ["DB_NAME"]  # e.g. 'my-database'
    
    # make sure environment variables are populated
    if instance_connection_name is None or db_user is None or db_pass is None or db_name is None:
        return Response(
            response=f"Missing database connection environment variables. Make sure each of these is populated: INSTANCE_CONNECTION_NAME, DB_USER, DB_PASS, & DB_NAME",
            status=400,
        )


    ip_type = IPTypes.PRIVATE if os.environ.get("PRIVATE_IP") is True else IPTypes.PUBLIC

    # initialize Cloud SQL Python Connector object
    connector = Connector()

    # get connection engine
    def getconn() -> pg8000.dbapi.Connection:
        engine: pg8000.dbapi.Connection = connector.connect(
            instance_connection_name,
            "pg8000",
            user=db_user,
            password=db_pass,
            db=db_name,
            ip_type=ip_type,
        )
        return engine

    # The Cloud SQL Python Connector can be used with SQLAlchemy
    # using the 'creator' argument to 'create_engine'
    pool = sqlalchemy.create_engine(
        "postgresql+pg8000://",
        creator=getconn#,
        # # [START_EXCLUDE]
        # # Pool size is the maximum number of permanent connections to keep.
        # pool_size=5,
        # # Temporarily exceeds the set pool_size if no connections are available.
        # max_overflow=2,
        # # The total number of concurrent connections for your application will be
        # # a total of pool_size and max_overflow.
        # # 'pool_timeout' is the maximum number of seconds to wait when retrieving a
        # # new connection from the pool. After the specified amount of time, an
        # # exception will be thrown.
        # pool_timeout=30,  # 30 seconds
        # # 'pool_recycle' is the maximum number of seconds a connection can persist.
        # # Connections that live longer than the specified amount of time will be
        # # re-established
        # pool_recycle=1800,  # 30 minutes
        # # [END_EXCLUDE]
    )
    return pool




if __name__ == '__main__': # This is just for local testing (not used when deployed on GCP)

    ## NOTE: need to run "gcloud auth login" in cli to run this locally (happens automatically in functions)
    
    # add local environment variable handling
    from dotenv import load_dotenv
    from pathlib import Path 
    dotenv_path = Path('variables.env')
    load_dotenv(dotenv_path=dotenv_path)

    # spin up flask app
    from functions_framework import create_app
    app = create_app(target="record_update")
    app.add_url_rule("/", view_func=record_update, methods=['GET', 'POST'])
    app.run(host='0.0.0.0', port=8080, debug=True) # or any port like 8081  