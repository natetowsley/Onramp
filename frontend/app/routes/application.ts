import Route from '@ember/routing/route';
import { service } from '@ember/service';
import type Store from '../services/store';

export interface HealthStatus {
  status: string;
  database: string;
}

export default class ApplicationRoute extends Route {
  @service declare store: Store;

  async model(): Promise<HealthStatus> {
    const { content } = await this.store.request<HealthStatus>({
      url: 'http://127.0.0.1:8000/api/health',
    });
    return content;
  }
}
