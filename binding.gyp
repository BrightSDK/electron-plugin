{
    "targets": [{
        "target_name": "brd_sdk",
        "sources": ["src/brd_sdk.cpp"],
        "defines": ["NAPI_VERSION=8"],
        "libraries": ["wintrust.lib", "crypt32.lib"]
    }]
}
