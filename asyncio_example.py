import asyncio
import time

async def task(name):
    print(f"Task {name} started")
    await asyncio.sleep(2)
    print(f"Task {name} finished")

async def main():
    start_time = time.time()

    tasks = []
    for i in range(3):
        tasks.append(asyncio.create_task(task(i)))

    await asyncio.gather(*tasks)

    end_time = time.time()
    print("Total time:", end_time - start_time)

if __name__ == "__main__":
    asyncio.run(main())
