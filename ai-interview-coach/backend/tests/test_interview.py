from interview import ingest_questions, start_interview, score_answer

def test_ingest_and_start(tmp_path, monkeypatch):
    qfile = tmp_path / 'questions_db.json'
    monkeypatch.setenv('QUESTIONS_DB', str(qfile))
    lines = ['What is OOP?', 'Explain HTTP status codes.']
    # ingest
    n = ingest_questions(lines)
    assert n == 2
    q = start_interview('dev','junior')
    assert type(q) is str
    res = score_answer('What is OOP?','Object oriented programming uses classes.')
    assert 'score' in res
