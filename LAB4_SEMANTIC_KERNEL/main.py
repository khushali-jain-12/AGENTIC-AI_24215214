import asyncio, os
from service_wrapper import StudentAnalysisService


async def main():
    os.makedirs("outputs", exist_ok=True)
    svc = StudentAnalysisService()

    print("\n--- Test 1: single function ---")
    raw = await svc.run_function("data", "load_data", path="data/students.csv")
    print(raw[:120], "...")

    print("\n--- Test 2: full chain ---")
    report = await svc.analyse_students("data/students.csv")
    print("\n" + report)
    with open("outputs/report.txt", "w") as f:
        f.write(report)

    print("\n--- Test 3: error handling (bad file) ---")
    try:
        await svc.analyse_students("data/missing.csv")
    except Exception as e:
        print("Caught:", e)

    print("\n--- Test 4: error handling (empty input) ---")
    try:
        await svc.analyse_students("")
    except Exception as e:
        print("Caught:", e)


if __name__ == "__main__":
    asyncio.run(main())
