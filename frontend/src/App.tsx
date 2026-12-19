import { Link, usePath } from './router.tsx'
import CoursesPage from './pages/CoursesPage.tsx'
import CoursePage from './pages/CoursePage.tsx'
import LessonPage from './pages/LessonPage.tsx'

function Screen({ path }: { path: string }) {
  const course = path.match(/^\/courses\/(\d+)\/?$/)
  if (course) return <CoursePage id={Number(course[1])} />
  const lesson = path.match(/^\/lessons\/(\d+)\/?$/)
  if (lesson) return <LessonPage id={Number(lesson[1])} />
  if (path === '/' || path === '/courses') return <CoursesPage />
  return (
    <section>
      <h1>Page not found</h1>
      <p>
        <Link href="/">Back to courses</Link>
      </p>
    </section>
  )
}

export default function App() {
  const path = usePath()
  return (
    <>
      <a className="skip" href="#main">
        Skip to content
      </a>
      <header className="bar">
        <Link href="/" className="brand">
          Lessons
        </Link>
        <nav aria-label="Main">
          <Link href="/" aria-current={path === '/' ? 'page' : undefined}>
            Courses
          </Link>
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        <Screen path={path} />
      </main>
    </>
  )
}
