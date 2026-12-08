"""Process-local workaround for Agent FRC 0.174.0 parallel runs.

concept_study_eval.py and meta_discover.py call ProcessPoolExecutor.imap_unordered, a
multiprocessing.Pool method that concurrent.futures does not have, so any --workers above 1
fails with AttributeError. Put this folder on PYTHONPATH for one command to add the method;
nothing outside that command changes. Remove it once the plugin is fixed.
"""

from concurrent.futures import ProcessPoolExecutor, as_completed

if not hasattr(ProcessPoolExecutor, "imap_unordered"):
    def _imap_unordered(self, fn, iterable):
        futures = [self.submit(fn, item) for item in iterable]
        for fut in as_completed(futures):
            yield fut.result()

    ProcessPoolExecutor.imap_unordered = _imap_unordered
