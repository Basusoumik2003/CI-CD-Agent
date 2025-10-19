from app.services.analyzer_service import detect_stack_by_files
import os, tempfile

def test_detect_node():
    tmp = tempfile.mkdtemp()
    open(os.path.join(tmp, "package.json"), "w").write('{}')
    assert detect_stack_by_files(tmp) == "Node.js"
