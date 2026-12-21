import type { TOC } from '@ember/component/template-only';
import type { HealthStatus } from '../routes/application';

const Application: TOC<{ Args: { model: HealthStatus } }> = <template>
  <h1>Onramp</h1>
  <p>Backend status: {{@model.status}}</p>
</template>;

export default Application;
