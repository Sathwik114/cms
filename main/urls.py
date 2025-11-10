from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.std_login, name='std_login'),
    path('login/', views.std_login, name='std_login'),
    path('logout/', views.std_logout, name='std_logout'),

    # Student & Faculty Courses
    path('my/', views.myCourses, name='myCourses'),
    path('my/<int:code>/', views.course_page, name='course'),
    path('facultyCourses/', views.facultyCourses, name='facultyCourses'),
    path('faculty/<int:code>/', views.course_page_faculty, name='faculty'),

    # Profiles
    path('profile/<str:id>/', views.profile, name='profile'),
    path('facultyProfile/<str:id>/', views.profile, name='profile_faculty'),

    # Announcements
    path('addAnnouncement/<int:code>/', views.addAnnouncement, name='addAnnouncement'),
    path('announcement/<int:code>/<int:id>/', views.deleteAnnouncement, name='deleteAnnouncement'),
    path('edit/<int:code>/<int:id>/', views.editAnnouncement, name='editAnnouncement'),
    path('update/<int:code>/<int:id>/', views.updateAnnouncement, name='updateAnnouncement'),


    path('guestStudent/', views.guestStudent, name='guestStudent'),
    path('guestFaculty/', views.guestFaculty, name='guestFaculty'),
    # Assignments
    path('addAssignment/<int:code>/', views.addAssignment, name='addAssignment'),
    path('assignment/<int:code>/<int:id>/', views.assignmentPage, name='assignmentPage'),
    path('assignments/<int:code>/', views.allAssignments, name='allAssignments'),
    path('student-assignments/<int:code>/', views.allAssignmentsSTD, name='student-assignments'),
    path('addSubmission/<int:code>/<int:id>/', views.addSubmission, name='addSubmission'),
    path('submission/<int:code>/<int:id>/', views.viewSubmission, name='submission'),
    path('gradeSubmission/<int:code>/<int:id>/<int:sub_id>/', views.gradeSubmission, name='gradeSubmission'),

    # Course Material
    path('course-material/<int:code>/', views.addCourseMaterial, name='addCourseMaterial'),
    path('course-material/<int:code>/<int:id>/', views.deleteCourseMaterial, name='deleteCourseMaterial'),

    # Courses & Departments
    path('courses/', views.courses, name='courses'),
    path('departments/', views.departments, name='departments'),
    path('access/<int:code>/', views.access, name='access'),

    # User Settings
    path('changePasswordPrompt/', views.changePasswordPrompt, name='changePasswordPrompt'),
    path('changePasswordFaculty/', views.changePasswordFaculty, name='changePasswordFaculty'),
    path('changePassword/', views.changePassword, name='changePassword'),
    path('changePhotoPrompt/', views.changePhotoPrompt, name='changePhotoPrompt'),
    path('changePhotoFaculty/', views.changePhotoFaculty, name='changePhotoFaculty'),
    path('changePhoto/', views.changePhoto, name='changePhoto'),

    # Utilities
    path('search/', views.search, name='search'),
    path('error/', views.error, name='error'),

    # Attendance
    path('attendance/<int:code>', views.attendance, name='attendance'),
    path('createRecord/<int:code>', views.createRecord, name='createRecord'),
    path('submitAttendance/<int:code>', views.submitAttendance, name='submitAttendance'),
    path('loadAttendance/<int:code>', views.loadAttendance, name='loadAttendance'),

    # Discussion
    path('discussion/<int:code>', views.discussion, name='discussion'),
    path('send/<int:code>/<int:std_id>', views.send, name='send'),
    path('message/<int:code>/<int:fac_id>', views.send_fac, name='send_fac'),

    # Quiz
    path('quiz/<int:code>', views.quiz, name='quiz'),
    path('addQuestion/<int:code>/<int:quiz_id>', views.addQuestion, name='addQuestion'),
    path('allQuizzes/<int:code>', views.allQuizzes, name='allQuizzes'),
    path('quizSummary/<int:code>/<int:quiz_id>', views.quizSummary, name='quizSummary'),
    path('myQuizzes/<int:code>', views.myQuizzes, name='myQuizzes'),
    path('startQuiz/<int:code>/<int:quiz_id>', views.startQuiz, name='startQuiz'),
    path('studentAnswer/<int:code>/<int:quiz_id>', views.studentAnswer, name='studentAnswer'),
    path('quizResult/<int:code>/<int:quiz_id>', views.quizResult, name='quizResult'),
]
