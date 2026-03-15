import json, pathlib
for notebook in ["Titanic-Data-Analysis/Titanic.ipynb", "Iris-Flower-Classifier/Iris.ipynb"]:
    data=json.loads(pathlib.Path(notebook).read_text(encoding='utf-8'))
    print('\n===', notebook, '===')
    for idx, cell in enumerate(data['cells']):
        if cell['cell_type']=='code':
            text=''.join(cell['source']).strip()
            if text:
                print(f'cell {idx}:', text.replace('\n',' ')[:160])
    print('total cells:', len(data['cells']))
