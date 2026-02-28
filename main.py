import json
from agents.scheduleB import ScheduleBAgent
from agents.form1040 import Form1040Agent

def main():
    with open("input.json") as f:
        data = json.load(f)

    scheduleB = ScheduleBAgent()
    scheduleBResponse = scheduleB.run(data)

    mergeContext = {**data, **scheduleBResponse}

    form1040 = Form1040Agent()
    result = form1040.run(mergeContext)

    print("Final result: ", result)

    with open("output/result.json", "w") as f:
        json.dump(result, f, indent=4)

if __name__ == "__main__":
    main()