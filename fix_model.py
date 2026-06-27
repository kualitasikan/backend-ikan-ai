import h5py
import json

filepath = 'models/model_ikan.h5'

f = h5py.File(filepath, mode='r+')

model_config = f.attrs.get('model_config')
if model_config is not None:
    # REVISI: Cek apakah formatnya bytes atau string biasa
    if isinstance(model_config, bytes):
        config_str = model_config.decode('utf-8')
    else:
        config_str = model_config

    model_config_dict = json.loads(config_str)
    
    # Menelusuri semua lapisan dan menghapus 'batch_shape'
    for layer in model_config_dict.get('config', {}).get('layers', []):
        config = layer.get('config', {})
        if 'batch_shape' in config:
            del config['batch_shape']
        if 'optional' in config:
            del config['optional']
    
    # REVISI: Simpan kembali sesuai format aslinya
    new_config_str = json.dumps(model_config_dict)
    if isinstance(model_config, bytes):
        f.attrs.modify('model_config', new_config_str.encode('utf-8'))
    else:
        f.attrs.modify('model_config', new_config_str)
        
    print("Berhasil! File model_ikan.h5 sudah dibersihkan.")
else:
    print("Gagal menemukan konfigurasi Keras di dalam file.")

f.close()