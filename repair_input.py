import h5py
import json

MODEL = "models/model_ikan.h5"

with h5py.File(MODEL, "r+") as f:
    config = f.attrs["model_config"]

    if isinstance(config, bytes):
        config = config.decode("utf-8")

    model_json = json.loads(config)

    for layer in model_json["config"]["layers"]:
        if layer["class_name"] == "InputLayer":

            if "batch_shape" not in layer["config"]:
                layer["config"]["batch_shape"] = [
                    None,
                    224,
                    224,
                    3
                ]

            print("InputLayer diperbaiki")
            break

    new_config = json.dumps(model_json)

    f.attrs.modify("model_config", new_config)

print("Selesai")