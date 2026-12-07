import { Component, signal } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly title = signal('Helpdesk');
  // read and write /api/health to check if the backend is up and running
  readonly health = signal<{ status: string } | null>(null);
  readonly apiUrl: string = 'http://localhost:8000/api';
  
  healthUrl(): string {
    return `${this.apiUrl}/health`;
  }

  checkHealth(event: Event): void {
    event.preventDefault();
    fetch(this.healthUrl())
      .then((response) => response.json())
      .then((data) => {
        this.health.set(data);
      })
      .catch((error) => {
        console.error('Error fetching health:', error);
        this.health.set({ status: 'error' });
      });
  }
}
