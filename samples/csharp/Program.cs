using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;

namespace PlantTracker;

public record Plant(string Name, int WaterEveryDays, DateTime LastWatered)
{
    public bool NeedsWater => DateTime.Today >= LastWatered.AddDays(WaterEveryDays);
}

public interface IReminder
{
    Task SendAsync(string message);
}

public sealed class ConsoleReminder : IReminder
{
    public Task SendAsync(string message)
    {
        Console.WriteLine($"[{DateTime.Now:HH:mm}] {message}");
        return Task.CompletedTask;
    }
}

public class Garden
{
    private readonly List<Plant> _plants = new();
    private readonly IReminder _reminder;

    public Garden(IReminder reminder) => _reminder = reminder;

    public int Count => _plants.Count;

    public void Add(Plant plant) => _plants.Add(plant);

    public async Task<int> RemindAsync()
    {
        var thirsty = _plants
            .Where(p => p.NeedsWater)
            .OrderBy(p => p.Name)
            .ToList();

        foreach (var plant in thirsty)
        {
            await _reminder.SendAsync($"Water the {plant.Name}!");
        }
        return thirsty.Count;
    }
}

public static class Program
{
    [STAThread]
    public static async Task Main()
    {
        var garden = new Garden(new ConsoleReminder());
        garden.Add(new Plant("basil", 2, DateTime.Today.AddDays(-3)));
        garden.Add(new Plant("cactus", 14, DateTime.Today.AddDays(-1)));
        garden.Add(new Plant("fern", 3, DateTime.Today.AddDays(-5)));

        int sent = await garden.RemindAsync();
        Console.WriteLine(sent > 0 ? $"{sent} reminders sent" : "All good");
    }
}
