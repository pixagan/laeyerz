# Copyright 2025 Pixagan Technologies
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


from laeyerz.flow.Node import Node
from laeyerz.nodes.apis.APICall import APICallNode
import uuid
import json
import datetime

class TowerConnector(Node):

    def __init__(self, name="TowerConnector", config={}):
        super().__init__(name, config)

      
        self.api = APICallNode("LaeyerzTowerCall")

        self.tower_url = "http://localhost:3000"

        if "tower_url" in config:
            self.tower_url = config.get("tower_url")

       
    

    def trace_llm(self, llm_model, inputs, response, llm_params):

        method = "POST"
        url = self.tower_url + "/api/llms"  #  + str(self.project_id)
        headers = {"Content-Type": "application/json"}
        params = {}

        #run_name = prompt[0]["content"][0:100]
        #print(run_name)

        body = {
            "model": json.dumps(llm_model,default=str),
            "params": json.dumps(llm_params,default=str), 
            "inputs": json.dumps(inputs,default=str),
            "response": json.dumps(response,default=str),
        }


        timeout = 10

        #print("Sending Trace to Tower: ", body)

        response = self.api.call( method="POST", url=url, headers=headers, params={} , body=body, timeout=timeout)

        #print("Tower Response: ", response)
        return response



    def trace_flow(self, name, model, inputs, outputs, steps, flow_params, flow_state, usage={}):

        #print("Sending Task Trace")

        method = "POST"
        url = self.tower_url + "/api/tasks" #+ str(self.project_id)
        headers = {"Content-Type": "application/json"}
        params = {}

        

        body = {
            "name": name,
            "model": json.dumps(model,default=str),
            "inputs": json.dumps(inputs,default=str),
            "params": json.dumps(flow_params,default=str),
            "outputs": json.dumps(outputs,default=str),
            "state": json.dumps(flow_state,default=str),
            "steps": json.dumps(steps,default=str),
            "status": "completed"
        }


      

        #print("Body : ", body.keys())
        #print("--------------------------------")
        #print("\n")


        timeout = 10

        response = self.api.call( method="POST", url=url, headers=headers, params={} , body=body, timeout=timeout)

        #print("Response", response)
        return inputs




    def add_project(self, project_name):

        method = "POST"
        url = self.tower_url + "/api/projects"
        headers = {"Content-Type": "application/json"}
        params = {}

        body = {
            "name": project_name
        }
        
        response = self.api.call( method="POST", url=url, headers=headers, params={} , body=body, timeout=timeout)
        return response



    def add_flow(self, flow_name):

        method = "POST"
        url = self.tower_url + "/api/flows"
        headers = {"Content-Type": "application/json"}
        params = {}

        body = {
            "name": flow_name
        }
        response = self.api.call( method="POST", url=url, headers=headers, params={} , body=body, timeout=timeout)
        return response



    def add_flow_architecture(self, flow_architecture):

        method = "POST"
        url = self.tower_url + "/api/flow_architectures"
        headers = {"Content-Type": "application/json"}
        params = {}

        body = {
            "name": flow_architecture_name
        }
        response = self.api.call( method="POST", url=url, headers=headers, params={} , body=body, timeout=timeout)
        return response