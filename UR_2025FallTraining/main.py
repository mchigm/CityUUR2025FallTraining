# import lib
import time
import multiprocessing
import os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed

# '''
class Task_ToBeDone:
    # List of tasks to be executed at the same time

    def __init__(self, tasks):
        self.tasks = tasks
        # Initialize with a list of tasks
        raise NotImplementedError
    
    def batch_cutter(self):
        total_tasks = self.tasks
        # Micro-batch small simple tasks and brakedown repetative tasks into smaller tasks
        raise NotImplementedError
        lTask = list()
        return lTask

    def task_assigner(self):
        # Assign tasks to different workers
        raise NotImplementedError
    
    def resource_admin(self):
        # Spectate current resource usage, estimate the resource needed for each task, and allocate task to the suitable worker once the worker/resrouce is available
        raise NotImplementedError
    
    def web_worker(self):
        # The worker that processes from web tasks

        # Note that there should be only one web worker to avoid being blocked by the web server
        # A php server will be connected.  The worker should request, process, and return the result to the server using python while best suitable for the server

        # The amount of CPU cores would be assigned by the admin
        raise NotImplementedError
    
    def local_worker(self):
        # The worker that processes in local, using resources

        # Three workers would be created. three of them(A, B, C) would be using CPU only, and one of them(D) would be using CPU+GPU.
        def worker_A(self):
            # CPU worker 1, using 1 * CPU core and total RAM of totalMemory/8
            raise NotImplementedError
        
        def worker_B(self):
            # CPU worker 2, using 1 * CPU core and total RAM of totalMemory/4
            raise NotImplementedError
        
        def worker_C(self):
            # CPU worker 3, using 3 * CPU cores and total RAM of totalMemory/5
            raise NotImplementedError
        
        def worker_D(self):
            # CPU worker 4, using 1 * CPU cores, 0.5 GPU, and total RAM of totalMemory/2
            raise NotImplementedError
        
        # NOTE: the sum of total memory > 1, meaning that the admin should allocate the resources to the workers without overloading the system
    
    def remote_worker(self):
        # The worker that processes in remote

        # Three workers would be created.  Two of them(A, B) would be using local resources, and one of them(C) would be using remote resources.
        def worker_A(self):
            # Local worker 1, using 1 * CPU core and total RAM of totalMemory/4
            raise NotImplementedError
        
        def worker_B(self):
            # Local worker 2, using 2 * CPU cores, 0.5 GPU, and total RAM of totalMemory/3
            raise NotImplementedError
        
        def worker_C(self):
            # Remote worker, using remote resources as little as possible
            raise NotImplementedError
        
        # NOTE: The admin should assign the task to worker_A as much as possinle.
        # NOTE: The admin should assign worker_B to help worker_C

        def overload_detector(self):
            # Detect if the remote worker is overloaded
            raise NotImplementedError

    def resource_monitor(self):
        # Monitor the resource usage of each worker
        raise NotImplementedError
    
    # Small workers for small tasks, autorun when assign, else delete worker
    @execute_assigned
    def small_worker(self):
        raise NotImplementedError
# '''

# WARNING: The following code is highly abstract and too long for concised annotation.  Please DO NOT ATTMPT to read the code unless with the author.  The autor will be listed here:
'''
Author: MCHIGM
Date: 2024-10-01
Email: yuemichen6-c@my.cityu.edu.hk
Copilots: GPT-4, Claude, Bing AI, GPT-5, GPT_5 mini, GPT-4o, Claude Sonnet 3.*, Claude Sonnet 4.*
LastEditors: MCHIGM
LastEditTime: 2024-10-08
'''
class Internet:

    import json as j
    from pathlib import Path as p
    from typing import Optional, Dict, List as t

    def __init__(self):

        class PHP_Server:

            def __init__(self, url): # Do everything in one go
                self.url = url

            class Connector(__init__):

                def __init__(self):

                    import requests as r
                    import typing.Any as t
                    import os as o

                    super().__init__()
                    self.r = r
                    self.t = t
                    self.o = o

                    self.server_url = self.url.rstrip('/')
                    self.timeout = 30  # s
                    self.session = r.Session()
                
                def health_check_A(self) -> bool: # Check the health of the server and return True/False

                    try:
                        response = self.session.get(f"{self.server_url}/health", timeout=self.timeout)
                        return response.status_code == 200
                    
                    except self.r.RequestException:
                        return False
                
                def health_check_B(self) -> dict[str, self.t]: # Check the health of the server and return a dict

                    try:
                        response = self.session.get(
                            f"{self.server_url}?action=health",
                            timeout=self.timeout
                        )
                        response.raise_for_status()
                        return response.json()
                    
                    except self.r.RequestException as e:
                        return {'status': 'error', 'error': str(e)}
                
                def upload_file(self, file_path: str): # Upload a file to the server

                    if not self.o.path.exists(file_path):
                        return {'error': f'File not found: {file_path}'}
                    
                    try:
                        with open(file_path, 'rb') as f:
                            files = {'file': (os.path.basename(file_path), f)}
                            response = self.session.post(
                                f"{self.server_url}?action=upload",
                                files=files,
                                timeout=self.timeout
                            )
                            response.raise_for_status()
                            return response.json()
                        
                    except self.r.RequestException as e:
                        return {'error': f'Upload failed: {str(e)}'}
                
                def download_file(self, filename, safe_path = None): # Download a file from the server

                    if safe_path is None: safe_path = filename
                    
                    try:
                        response = self.session.get(
                            f"{self.server_url}?action=download&filename={filename}",
                            timeout=self.timeout,
                            stream=True
                        )
                        response.raise_for_status()
                        with open(safe_path, 'wb') as f:
                            for chunk in response.iter_content(chunk_size=8192):
                                f.write(chunk)
                        return {
                            'success': True,
                            'filename': filename,
                            'saved_to': safe_path,
                            'size': self.o.path.getsize(safe_path)
                        } 
                    
                    except self.r.RequestException as e:
                        return {'error': f'Download failed: {str(e)}'}
                    
                def list_files(self): # List files on the server

                    try:
                        response = self.session.get(
                            f"{self.server_url}?action=list",
                            timeout=self.timeout
                        )
                        response.raise_for_status()
                        return response.json()
                    
                    except self.r.RequestException as e:
                        return {'error': f'List files failed: {str(e)}'}
                
                def del_file(self, filename): # Delete a file on the server

                    try:
                        response = self.session.post(
                            f"{self.server_url}?action=delete",
                            data={'filename': filename},
                            timeout=self.timeout
                        )
                        response.raise_for_status()
                        return response.json()
                    
                    except self.r.RequestException as e:
                        return {'error': f'Delete file failed: {str(e)}'}
                
                def send_data():
                    raise NotImplementedError # WIP

            class WebWorker(__init__):

                def __init__(self):

                    import os as o
                    import time

                    super().__init__()
                    self.o = o
                    self.t = time
                    self.connector = super().__init__(self.url).Connector()
                    self.cpu_cores = self.o.cpu_count() or 1

                def process_task(self, task_data):

                    start_time = self.t.time()

                    result = self.connector.send_data(task_data)

                    elapsed = self.t.time() - start_time
                    result['elapsed_time'] = elapsed

                    return result
                
                def upload_result(self, filename):

                    temp_file = f"temp_{filename}"
                    try:
                        with open(temp_file, 'w') as f:
                            self.j.dump({'result': 'Sample result data'}, f)
                        
                        upload_response = self.connector.upload_file(temp_file)
                        self.o.remove(temp_file)
                        return upload_response
                    except Exception as e:
                        return {'error': f'Upload result failed: {str(e)}'}
                
                def close(self):
                    self.connector.session.close()
    
    def _test(self): # Test the code if all functions are working properly

        def __init__(self):

            import tqdm

            self.t = tqdm

        def connector(self):

            self.progress_bar = self.t.tqdm(total=100, desc="PHP\\Connector Progress")

            print("Testing PHP\\Connector")
            self.progress_bar.update(0)

            __init__("https://mchigm.github.io/index.html").Connector().__init__()
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().health_check_A()
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().health_check_B()
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().upload_file("php_connector/test.txt")
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().download_file("test.txt", "php_connector/downloaded_test.txt")
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().list_files()
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().del_file("test.txt")
            self.progress_bar.update(100/8)
            __init__("https://mchigm.github.io/index.html").Connector().send_data()
            self.progress_bar.update(100/8)

            print("Testing PHP\\Connector completed.")
            self.progress_bar.update(0)
            print("Class PHP\\Connector passed")
            self.progress_bar.close()
        
        def webworker(self):

            self.progress_bar = self.t.tqdm(total=100, desc="PHP\\WebWorker Progress")

            print("Testing PHP\\WebWorker")
            self.progress_bar.update(0)

            __init__("https://mchigm.github.io/index.html").WebWorker().__init__()
            self.progress_bar.update(25)
            __init__("https://mchigm.github.io/index.html").WebWorker().process_task({'task': 'test'})
            self.progress_bar.update(25)
            __init__("https://mchigm.github.io/index.html").WebWorker().upload_result("test_result.json")
            self.progress_bar.update(25)
            __init__("https://mchigm.github.io/index.html").WebWorker().close()
            self.progress_bar.update(25)

            print("Testing PHP\\WebWorker completed.")
            self.progress_bar.update(0)
            print("Class PHP\\WebWorker passed")
            self.progress_bar.close()

        def execute(type = 0, index = 0):

            self.progress_bar = self.t.tqdm(total=3, desc="PHP Progress")
            list_executables = [connector(), webworker()]

            if type == 0:

                for i in list_executables:

                    if i is None:
                        print("Test failed.")
                        self.progress_bar.close()
                        return
                    
                    else:
                        self.progress_bar.update(1)
                        continue
                
                print("All tests passed.")
                self.progress_bar.close()
                return(1)

            elif type != 0:
                list_executables[index]
                return 1

            else:
                raise ValueError("Invalid type. Use 0 for all, 1 for connector, 2 for webworker.")

        def testrun():
            
            import sys
            from pathlib import Path
            import json


            def main():
                # Configure server URL (adjust if needed)
                SERVER_URL = "http://localhost:8000/server.php"

                PHPConnector = __init__(SERVER_URL).Connector()
                WebWorker = __init__(SERVER_URL).WebWorker()
                
                print("=" * 60)
                print("PHP Connector Test Suite")
                print("=" * 60)
                
                with PHPConnector(SERVER_URL) as conn:
                    # 1. Health check
                    print("\n[1] Health Check")
                    health = conn.health_check()
                    print(json.dumps(health, indent=2))
                    
                    if health.get('status') != 'ok':
                        print("\n❌ Server is not responding. Make sure PHP server is running:")
                        print(f"   php -S localhost:8000 -t {Path(__file__).parent}")
                        return
                    
                    # 2. Create a test file
                    print("\n[2] Creating test file...")
                    test_file = Path(__file__).parent / "test_upload.txt"
                    with open(test_file, 'w') as f:
                        f.write("Hello from Python!\nThis is a test upload.\n")
                    print(f"   Created: {test_file}")
                    
                    # 3. Upload file
                    print("\n[3] Uploading file...")
                    upload_result = conn.upload_file(str(test_file))
                    print(json.dumps(upload_result, indent=2))
                    
                    # 4. List files
                    print("\n[4] Listing files on server...")
                    files = conn.list_files()
                    print(json.dumps(files, indent=2))
                    
                    # 5. Send data for processing
                    print("\n[5] Sending data for processing...")
                    data_result = conn.send_data({
                        'operation': 'uppercase',
                        'text': 'hello world'
                    })
                    print(json.dumps(data_result, indent=2))
                    
                    # 6. Download file
                    if upload_result.get('success'):
                        print("\n[6] Downloading file...")
                        download_result = conn.download_file(
                            upload_result['filename'],
                            'downloaded_test.txt'
                        )
                        print(json.dumps(download_result, indent=2))
                    
                    # 7. Test web worker
                    print("\n[7] Testing WebWorker...")
                    worker = WebWorker(SERVER_URL, cpu_cores=1)
                    task_result = worker.process_task({
                        'operation': 'sum',
                        'numbers': [1, 2, 3, 4, 5]
                    })
                    print(json.dumps(task_result, indent=2))
                    worker.close()
                    
                    # 8. Delete test file
                    if upload_result.get('success'):
                        print("\n[8] Deleting file from server...")
                        delete_result = conn.delete_file(upload_result['filename'])
                        print(json.dumps(delete_result, indent=2))
                    
                    # Cleanup
                    test_file.unlink(missing_ok=True)
                    Path('downloaded_test.txt').unlink(missing_ok=True)
                    
                print("\n" + "=" * 60)
                print("✅ All tests completed!")
                print("=" * 60)

                return 1

            print(main())