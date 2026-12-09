import type { CodegenConfig } from "@graphql-codegen/cli";
import * as dotenv from "dotenv";

dotenv.config();

let schema = `${process.env.NUXT_PUBLIC_API_URL}/graphql`;
if ("CODEGEN_SCHEMA" in process.env && process.env.CODEGEN_SCHEMA) {
    schema = process.env.CODEGEN_SCHEMA;
}

const sharedConfig = {
    useTypeImports: true,
    nonOptionalTypename: true,
    enumType: "const",
    avoidOptionals: true,
    scalars: {
        DateTime: "string",
        JSONString: "string",
    },
};

const config: CodegenConfig = {
    schema,
    documents: [
        "app/**/*.vue",
        "app/composables/*.ts",
        "app/stores/*.ts",
        "app/middleware/*.ts",
        "app/shared/validators/*.ts",
        "!**/node_modules/**",
    ],
    ignoreNoDocuments: true, // for better experience with the watcher,
    generates: {
        "./app/generated/gql/": {
            preset: "client",
            config: sharedConfig,
        },
        // The client preset only generates the types actually used in queries
        // and mutations, but not all types exposed in the schema.
        // The ["typescript"] plugin generates all types, but it cannot be
        // added to the client preset, so we have to generate a separate file.
        "./app/generated/gql/schema-types.ts": {
            plugins: ["typescript"],
            config: {
                ...sharedConfig,

            },
        }
    },
};

export default config;
