import type { CodegenConfig } from "@graphql-codegen/cli";
import * as dotenv from "dotenv";

dotenv.config();

let schema = `${process.env.NUXT_PUBLIC_API_URL}/graphql`;
if ("CODEGEN_SCHEMA" in process.env && process.env.CODEGEN_SCHEMA) {
    schema = process.env.CODEGEN_SCHEMA;
}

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
            config: {
                useTypeImports: true,
                nonOptionalTypename: true,
                scalars: {
                    DateTime: "string",
                },
            },
        },
    },
};

export default config;
