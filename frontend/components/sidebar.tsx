import { Home, Briefcase, BarChart } from 'lucide-react';
import { ThemeToggle } from './theme-toggle';

export function Sidebar() {
  return (
    <aside className="w-64 bg-sidebar p-4 flex flex-col">
      <div>
        <div className="flex items-center mb-8">
          <Briefcase className="text-sidebar-primary" />
          <h1 className="text-xl font-bold ml-2 text-sidebar-foreground">AutoCareer.AI</h1>
        </div>
        <nav>
          <ul>
            <li className="mb-4">
              <a href="#" className="flex items-center text-sidebar-foreground hover:text-sidebar-accent-foreground">
                <Home className="mr-2" />
                Dashboard
              </a>
            </li>
            <li>
              <a href="#" className="flex items-center text-sidebar-foreground hover:text-sidebar-accent-foreground">
                <BarChart className="mr-2" />
                Reports
              </a>
            </li>
          </ul>
        </nav>
      </div>
      <div className="mt-auto">
        <ThemeToggle />
      </div>
    </aside>
  );
}
