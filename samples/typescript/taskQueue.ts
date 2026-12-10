// A small typed task queue with retries and priorities.
type Priority = "low" | "normal" | "high";

enum Status {
  Pending,
  Running,
  Done,
  Failed,
}

interface Task<T> {
  id: number;
  name: string;
  priority: Priority;
  run: () => Promise<T>;
  status?: Status;
}

const PRIORITY_ORDER: Record<Priority, number> = { high: 0, normal: 1, low: 2 };

export class TaskQueue<T = unknown> {
  private tasks: Task<T>[] = [];
  private nextId = 1;

  constructor(private readonly maxRetries = 2) {}

  add(name: string, run: () => Promise<T>, priority: Priority = "normal"): number {
    const id = this.nextId++;
    this.tasks.push({ id, name, run, priority, status: Status.Pending });
    this.tasks.sort((a, b) => PRIORITY_ORDER[a.priority] - PRIORITY_ORDER[b.priority]);
    return id;
  }

  async drain(): Promise<Map<number, T | Error>> {
    const results = new Map<number, T | Error>();

    for (const task of this.tasks) {
      task.status = Status.Running;
      for (let attempt = 0; attempt <= this.maxRetries; attempt++) {
        try {
          results.set(task.id, await task.run());
          task.status = Status.Done;
          break;
        } catch (err) {
          if (attempt === this.maxRetries) {
            task.status = Status.Failed;
            results.set(task.id, err instanceof Error ? err : new Error(String(err)));
          }
        }
      }
    }
    return results;
  }

  get pending(): number {
    return this.tasks.filter((t) => t.status === Status.Pending).length;
  }
}

const queue = new TaskQueue<string>();
queue.add("say hi", async () => `hello at ${new Date().toISOString()}`, "high");
queue.add("flaky", async () => {
  if (Math.random() < 0.5) throw new Error("try again");
  return "ok";
});

queue.drain().then((results) => console.log([...results.entries()]));
